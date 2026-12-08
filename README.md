# Agent Skills: coding

This repository authors portable semantic coding Skills in one installable tree. The collection guides agents through analysis, design, planning, implementation, review, documentation, policy, testing, tools, Git work, and Skill authoring. Generic workflows work across agent products; named tool Skills declare the tools they require.

## Layout

- `skills/<public-id>/`: authored instructions, references, scripts, assets, and provider metadata; also the portable installation unit
- `contracts/skills.toml`: public ID, activation, role, permission, and semantic-composition inventory
- `contracts/install-targets.toml`: installation and optional plugin boundaries
- `skills/skills-routing/references/routing.toml`: installed scope contract of Skill clusters and handoffs between neighboring Skills
- `tests/fixtures/selection-probes.toml`: uninstalled paired selection probes for discovery audits
- `docs/architecture/`: stable maintenance truth
- Evolution material is maintained under `$AGENT_ARCHITECTURE_DIR/docs/plans/skills/` and `docs/evaluations/skills/`; inert originals live in that repository's `archived/agent-skills/`. Product checks and installation work independently of that checkout.

The local `mise.toml` declares `AGENT_ARCHITECTURE_DIR`, `AGENT_SKILLS_DIR`, and `PI_EXTENSIONS_DIR`. Use those resolved roots for cross-repository maintenance; copy `.mise.local.toml.example` to the ignored `.mise.local.toml` to override a different local layout. Its optional `TMPDIR` setting overrides the retained runtime/temporary root; see `$AGENT_ARCHITECTURE_DIR/docs/contracts/workspace-and-repository-invariants.md`. Shared ownership and vocabulary live at `$AGENT_ARCHITECTURE_DIR/docs/architecture/repository-boundaries.md`.

Compatible agent environments may use the Skills independently and implement their own mechanics; these authoring contracts remain private to this repository.

## Skill Composition

See the [quickstart](docs/quickstart.md#choose-a-skill) to choose a Skill and the [composition contract](docs/architecture/skill-composition.md) for how Skills work together.

For explicit cross-session work in Herdr App/Core, use [herdr-handoff](skills/herdr-handoff/SKILL.md) to hand over delivery or [herdr-delegate](skills/herdr-delegate/SKILL.md) to have the other main return changes for review. For example: “Use herdr-delegate with agent=codex to implement this plan.” These Skills require Herdr App/Core and the separately installed official `herdr-core` Skill; each main retains its native subagent tools and routing.

## Maintain And Check

For Skill instructions, references, or inventory changes, check the authored contracts and resource closure:

```bash
mise exec -- python3 scripts/check-contracts.py
mise exec -- python3 scripts/check-install-surface.py
```

Run focused tests for changed executable behavior. Regenerate diagrams with their owned renderer when their sources or rendering change. Batch related edits before repeating checks and reuse still-applicable results after repair.

For broad product impact or explicit delivery acceptance, use `mise run check` (or the independent `bash scripts/check.sh`). The main agent coordinates full and integration checks; delegated workers normally provide local feedback. Pytest covers the standalone runner's copy, isolation, cleanup, and failure handling with local fixtures. Run the separate acceptance entrypoint when disposable-checkout independence needs proof; ordinary pytest does not recursively rerun the product checks:

```bash
python3 scripts/run-standalone-check.py
```

## Project Environment

Use `mise run check` or `mise exec -- <command>` for this checkout's development context, including commands launched from subdirectories. `mise.toml` binds this repository's own source root to the current checkout and evaluates [`scripts/checkout-env.sh`](scripts/checkout-env.sh). The independently supported `bash scripts/check.sh` sources the same helper independently of mise, a sibling repository, and personal global configuration.

The helper places `UV_PROJECT_ENVIRONMENT` and pytest's cache under `${XDG_CACHE_HOME:-$HOME/.cache}`, keyed by a SHA-256 digest of the checkout's physical path so each worktree has isolated mutable state. It uses the platform's `sha256sum` or `shasum -a 256`. `PYTEST_ADDOPTS` retains caller options and appends the project cache setting, so direct `mise exec -- uv run pytest` also avoids a shared global pytest state directory. uv's package cache keeps its native/caller default; Ruff respects an existing `RUFF_CACHE_DIR` and otherwise uses the external cache root's `ruff/` directory. Normal Python entrypoints suppress bytecode writes. The helper selects paths; environment creation and deletion remain separate operations.

An explicit nonempty caller `TMPDIR` takes precedence over global mise defaults; otherwise mise uses the global value or `~/tmp/agent-arch`. A standalone check outside mise keeps the caller's native temporary-directory behavior. The workspace contract governs shared retained-artifact placement; cache settings govern caches. Crossing projects requires entering the target context to replace inherited project environment paths, including when changing cwd or using `uv --project`.

## Local Use

Use the [quickstart](docs/quickstart.md) to install, refresh, or remove Skills with `npx skills`. The [install contract](docs/architecture/install-surface.md) covers independent copies, discovery paths, and optional Claude and Codex plugins.

## Acknowledgements

The collection builds on the open [Agent Skills specification](https://agentskills.io/) and ideas from the broader open-source agent tooling community.
