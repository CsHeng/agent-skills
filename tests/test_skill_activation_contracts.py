from __future__ import annotations

import tempfile
import tomllib
import unittest
from pathlib import Path
from typing import Any

from scripts import skill_activation

REPO_ROOT = Path(__file__).resolve().parents[1]


def load_contract() -> dict[str, Any]:
    with (REPO_ROOT / "contracts" / "skills.toml").open("rb") as handle:
        return tomllib.load(handle)


class SkillActivationContractTests(unittest.TestCase):
    def test_projection_table_has_the_approved_capability_mapping(self) -> None:
        contract = load_contract()

        self.assertEqual(
            {
                "baseline": True,
                "conditional": True,
                "composition": False,
                "explicit": False,
                "native": True,
            },
            {
                mode: entry["codex_allow_implicit_invocation"]
                for mode, entry in contract["activation_modes"].items()
            },
        )

    def test_missing_or_invalid_mode_and_role_are_rejected(self) -> None:
        contract = load_contract()
        contract["skills"]["analyze-project"].pop("activation_mode")
        contract["skills"]["design-change"]["activation_mode"] = "sometimes"
        contract["skills"]["plan-change"]["default_role"] = "boss"

        errors = skill_activation.validate_activation_contract(
            contract, REPO_ROOT, check_sources=False
        )

        self.assertTrue(any("analyze-project: missing activation_mode" in error for error in errors))
        self.assertTrue(any("design-change: invalid activation_mode" in error for error in errors))
        self.assertTrue(any("plan-change: invalid default_role" in error for error in errors))

    def test_projection_drift_is_rejected(self) -> None:
        contract = load_contract()
        contract["activation_modes"]["composition"][
            "codex_allow_implicit_invocation"
        ] = True

        errors = skill_activation.validate_activation_contract(
            contract, REPO_ROOT, check_sources=False
        )

        self.assertTrue(
            any(
                "activation_modes.composition.codex_allow_implicit_invocation"
                in error
                for error in errors
            )
        )

    def test_authored_legacy_boolean_is_rejected(self) -> None:
        contract = load_contract()
        contract["skills"]["analyze-project"]["implicit_invocation"] = True

        errors = skill_activation.validate_activation_contract(
            contract, REPO_ROOT, check_sources=False
        )

        self.assertTrue(any("authored implicit_invocation" in error for error in errors))

    def test_authored_metadata_policy_and_frontmatter_are_checked(self) -> None:
        contract = load_contract()
        contract["skills"] = {"fixture": contract["skills"]["analyze-project"]}
        contract["skills"]["fixture"]["activation_mode"] = "composition"

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill_dir = root / "skills" / "fixture"
            (skill_dir / "agents").mkdir(parents=True)
            (skill_dir / "SKILL.md").write_text(
                """---
name: fixture
description: Fixture.
disable-model-invocation: true
---
""",
                encoding="utf-8",
            )
            (skill_dir / "agents" / "openai.yaml").write_text(
                """interface:
  display_name: Fixture
policy:
  allow_implicit_invocation: true
""",
                encoding="utf-8",
            )

            errors = skill_activation.validate_activation_contract(
                contract, root, check_sources=True
            )

        self.assertTrue(any("Codex invocation policy must match activation_mode" in error for error in errors))
        self.assertTrue(any("unsupported shared frontmatter" in error for error in errors))

    def test_missing_authored_codex_policy_is_rejected(self) -> None:
        contract = load_contract()
        contract["skills"] = {"fixture": contract["skills"]["review-design"]}
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            skill = root / "skills/fixture"
            (skill / "agents").mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: fixture\ndescription: Fixture.\n---\n", encoding="utf-8"
            )
            (skill / "agents/openai.yaml").write_text(
                "interface:\n  display_name: Fixture\n", encoding="utf-8"
            )

            errors = skill_activation.validate_activation_contract(
                contract, root, check_sources=True
            )

        self.assertTrue(any("Codex invocation policy must match activation_mode" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
