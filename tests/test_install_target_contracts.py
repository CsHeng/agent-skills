"""Installation boundaries for the directly authored Skill collection."""

from __future__ import annotations

import json
import os
import tomllib
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


class InstallTargetContractTests(unittest.TestCase):
    def test_installation_uses_independent_copies_and_explicit_updates(self) -> None:
        with (REPO_ROOT / "contracts" / "install-targets.toml").open("rb") as handle:
            installation = tomllib.load(handle)["installation"]
        self.assertEqual("skills", installation["source"])
        self.assertEqual("npx skills@latest", installation["recommended_manager"])
        self.assertEqual("~/.agents/skills", installation["recommended_user_root"])
        self.assertEqual("independent-copy", installation["content_boundary"])
        self.assertEqual("explicit-install-or-update", installation["update_policy"])
        self.assertEqual(
            "one-active-discovery-path-per-tool-and-public-id",
            installation["duplicate_invariant"],
        )

    def test_marketplaces_resolve_provider_manifests_and_executable_entrypoints(self) -> None:
        claude = json.loads(
            (REPO_ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8")
        )
        codex_root = REPO_ROOT / ".codex-marketplace"
        codex = json.loads(
            (codex_root / ".agents/plugins/marketplace.json").read_text(encoding="utf-8")
        )
        claude_entry = next(entry for entry in claude["plugins"] if entry["name"] == "coding")
        codex_entry = next(entry for entry in codex["plugins"] if entry["name"] == "coding")
        claude_source = (REPO_ROOT / claude_entry["source"]).resolve(strict=True)
        self.assertEqual("local", codex_entry["source"]["source"])
        codex_source = codex_root / codex_entry["source"]["path"]
        if os.environ.get("STANDALONE_CHECK_ACTIVE") == "1":
            # The disposable check intentionally copies regular files, not symlinks.
            self.assertFalse(codex_source.exists() or codex_source.is_symlink())
            codex_source = REPO_ROOT
        else:
            codex_source = codex_source.resolve(strict=True)
        self.assertEqual(REPO_ROOT, claude_source)
        self.assertEqual(REPO_ROOT, codex_source)

        claude_plugin = json.loads(
            (claude_source / ".claude-plugin/plugin.json").read_text(encoding="utf-8")
        )
        codex_plugin = json.loads(
            (codex_source / ".codex-plugin/plugin.json").read_text(encoding="utf-8")
        )
        self.assertEqual(REPO_ROOT / "skills", (codex_source / codex_plugin["skills"]).resolve(strict=True))
        commands = [
            hook["command"]
            for event in claude_plugin["hooks"]["PostToolUse"]
            for hook in event["hooks"]
            if hook["type"] == "command"
        ]
        self.assertTrue(commands, "Claude PostToolUse needs an executable hook")
        prefix = "${CLAUDE_PLUGIN_ROOT}/"
        entrypoints = [REPO_ROOT / "install.sh", REPO_ROOT / "install-codex.sh"]
        for command in commands:
            self.assertTrue(command.startswith(prefix), command)
            entrypoints.append(claude_source / command.removeprefix(prefix))
        for entrypoint in entrypoints:
            self.assertTrue(entrypoint.is_file(), entrypoint)
            self.assertTrue(os.access(entrypoint, os.X_OK), entrypoint)

    def test_both_provider_manifests_share_the_authored_collection(self) -> None:
        expected_repository = "https://github.com/CsHeng/agent-skills"
        for manifest_path in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
            manifest = json.loads((REPO_ROOT / manifest_path).read_text(encoding="utf-8"))
            self.assertEqual(expected_repository, manifest["homepage"])
            self.assertEqual(expected_repository, manifest["repository"])
        self.assertTrue((REPO_ROOT / "skills").is_dir())


if __name__ == "__main__":
    unittest.main()
