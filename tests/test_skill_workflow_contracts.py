from __future__ import annotations

import tomllib
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

class WorkflowContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with (REPO_ROOT / "contracts/skills.toml").open("rb") as handle:
            cls.contract = tomllib.load(handle)

    def test_obsolete_controller_contracts_are_absent(self) -> None:
        self.assertFalse((REPO_ROOT / "contracts/lifecycle.toml").exists())
        self.assertFalse((REPO_ROOT / "contracts/workflow-modes.toml").exists())

    def test_ordinary_workflows_have_no_universal_review_or_plan_gate(self) -> None:
        skills = self.contract["skills"]
        for skill_id in ("design-change", "plan-change", "implement-change", "review-change"):
            with self.subTest(skill=skill_id):
                for dependency in skills[skill_id].get("semantic_requires", []):
                    self.assertNotIn(
                        skills[dependency]["category"], ("workflow", "review-component")
                    )
        self.assertTrue(skills["implement-change"]["requires_explicit_user_request"])
        self.assertNotIn("requires_approved_plan", skills["implement-change"])

    def test_truth_mutation_uses_explicit_authority_without_synthetic_plan(
        self,
    ) -> None:
        skills = self.contract["skills"]
        for skill_id in ("sync-truth", "organize-docs", "reconcile-session"):
            with self.subTest(skill=skill_id):
                self.assertTrue(skills[skill_id]["requires_explicit_user_request"])
                self.assertNotIn("requires_approved_plan", skills[skill_id])

    def test_review_targets_are_references_inside_review_change(self) -> None:
        skills = self.contract["skills"]
        for retired_id in ("review-design", "review-plan", "review-implementation"):
            self.assertNotIn(retired_id, skills)
            self.assertFalse((REPO_ROOT / "skills" / retired_id).exists())
        for target in ("design", "plan", "implementation"):
            self.assertTrue(
                (REPO_ROOT / "skills/review-change/references" / f"{target}.md").is_file()
            )


if __name__ == "__main__":
    unittest.main()
