from __future__ import annotations

import tomllib
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


class SmartCommitTriggerContractTest(unittest.TestCase):
    def test_contract_allows_intent_gated_model_selection(self) -> None:
        with (REPO_ROOT / "contracts" / "skills.toml").open("rb") as handle:
            contract = tomllib.load(handle)["skills"]["smart-commit"]

        self.assertEqual(contract["category"], "tool")
        self.assertEqual(contract["activation_mode"], "native")
        self.assertEqual(contract["default_role"], "primary")
        self.assertNotIn("implicit_invocation", contract)
        self.assertTrue(contract["requires_explicit_user_request"])

if __name__ == "__main__":
    unittest.main()
