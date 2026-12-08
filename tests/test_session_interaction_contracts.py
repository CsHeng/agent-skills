"""Structural checks for installed session references and routing ownership."""

from __future__ import annotations

import tomllib
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


class SessionSurfaceContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with (REPO_ROOT / "contracts/skills.toml").open("rb") as handle:
            skills = tomllib.load(handle)["skills"]
        cls.routing_id, routing_entry = next(
            (skill_id, entry)
            for skill_id, entry in skills.items()
            if entry.get("routing_contract")
        )
        cls.routing_path = REPO_ROOT / "skills" / cls.routing_id / routing_entry["routing_contract"]

    def test_session_boundary_method_belongs_to_the_router(self) -> None:
        with self.routing_path.open("rb") as handle:
            routing = tomllib.load(handle)

        members = {
            member for cluster in routing["clusters"] for member in cluster["members"]
        }
        self.assertIn(f"{self.routing_id}:memory-boundary", members)


if __name__ == "__main__":
    unittest.main()
