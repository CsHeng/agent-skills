from __future__ import annotations

import copy
import importlib.util
import tomllib
import unittest
from pathlib import Path
from types import ModuleType

REPO_ROOT = Path(__file__).resolve().parents[1]


def load_checker() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "check_contracts", REPO_ROOT / "scripts/check-contracts.py"
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("failed to load scripts/check-contracts.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_contract() -> dict[str, object]:
    with (REPO_ROOT / "contracts/skills.toml").open("rb") as handle:
        return tomllib.load(handle)


class SemanticSkillContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.checker = load_checker()

    def test_unknown_dependency_is_rejected(self) -> None:
        contract = copy.deepcopy(load_contract())
        contract["skills"]["design-change"]["semantic_requires"] = ["missing"]

        errors = self.checker.validate_semantic_contracts(contract, REPO_ROOT)

        self.assertTrue(any("unknown skill: missing" in error for error in errors))

    def test_cycle_is_rejected(self) -> None:
        contract = copy.deepcopy(load_contract())
        contract["skills"]["design-change"]["semantic_requires"] = ["plan-change"]
        contract["skills"]["plan-change"]["semantic_requires"] = ["design-change"]

        errors = self.checker.validate_semantic_contracts(contract, REPO_ROOT)

        self.assertTrue(any("contains a cycle" in error for error in errors))

    def test_composition_skill_needs_a_composer_other_than_the_router(self) -> None:
        contract = copy.deepcopy(load_contract())
        skills = contract["skills"]
        skills["close-change"]["activation_mode"] = "composition"
        routing_entry = next(
            entry for entry in skills.values() if entry.get("routing_contract")
        )
        routing_entry["semantic_requires"] = ["close-change"]

        errors = self.checker.validate_semantic_contracts(contract, REPO_ROOT)

        self.assertTrue(
            any("close-change: composition-only skill needs" in error for error in errors)
        )

        skills["implement-change"]["semantic_requires"].append("close-change")
        self.assertEqual(
            [], self.checker.validate_semantic_contracts(contract, REPO_ROOT)
        )

    def test_review_component_evaluators_cannot_delegate(self) -> None:
        contract = copy.deepcopy(load_contract())
        contract["skills"]["synthetic-evaluator"] = {
            "category": "review-component",
            "activation_mode": "composition",
            "default_role": "evaluator",
            "may_mutate_repo": False,
            "may_spawn_agent": True,
        }

        errors = self.checker.validate_semantic_contracts(contract, REPO_ROOT)

        self.assertTrue(any("cannot delegate" in error for error in errors))

    def test_review_component_evaluators_stay_read_only(self) -> None:
        contract = copy.deepcopy(load_contract())
        contract["skills"]["synthetic-evaluator"] = {
            "category": "review-component",
            "activation_mode": "composition",
            "default_role": "evaluator",
            "may_mutate_repo": True,
            "may_spawn_agent": False,
        }

        errors = self.checker.validate_semantic_contracts(contract, REPO_ROOT)

        self.assertTrue(any("read-only" in error for error in errors))

    def test_review_change_keeps_its_own_delegation_ability(self) -> None:
        contract = load_contract()
        self.assertTrue(contract["skills"]["review-change"]["may_spawn_agent"])

    def test_planning_semantics_do_not_grant_spawn_authority(self) -> None:
        contract = load_contract()
        self.assertFalse(contract["skills"]["plan-change"]["may_spawn_agent"])
        self.assertTrue(contract["skills"]["implement-change"]["may_spawn_agent"])


if __name__ == "__main__":
    unittest.main()
