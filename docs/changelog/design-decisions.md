# Design Decisions

## 2026-12-26 — Explicit-Request Session Reconciliation

`reconcile-session` joins the portable workflow Skills as a `native` entry gated by `requires_explicit_user_request = true`, composing `sync-truth` and `organize-docs`. Long multi-topic conversations and fresh cross-session reviews need a three-way reconciliation among conversation intent and claims, verified code or read-only live state, and repository documentation and Open Questions. Keeping that audit separate preserves `sync-truth` for updating stable docs from one known verified change and `close-change` for read-only single-change delivery readiness.

Conversation claims establish intent and candidates while code, diffs, and read-only runtime evidence establish implemented state, so every "done" claim is checked before entering docs or the landed-work review table. Unimplemented consensus merges into the repository's Open Questions owner with agreed-direction items distinguished from undecided design choices and prematurely promoted active-rule prose demoted. Wrap-up requests persist uncontested Open Question merges and verified truth updates directly while holding genuine contract contradictions read-only for user adjudication; audit-only requests keep the repository untouched.

## 2026-12-16 — Docker Image Build Scope

`docker-image-build` replaces `docker-multiarch-build`. Single-platform builds have the same Dockerfile, builder lifecycle and publication decisions as multi-platform builds. A CI dependency cache hit can coexist with a cold image build, so the Skill distinguishes job caches, layer results and mutable mounts. Cross-compilation and multi-platform validation move to a reference selected by the requested targets. Projects own storage locations, budgets and delivery destinations.

## 2026-11-21 — Explicit Simplify Entry

The simplification method moves from a `skills-routing` reference into the explicit `simplify` Skill, so one named entry owns both the method and a periodic cleanup across code, comments, tests, lint rules, and documents. `skills-routing:simplification` is retired and the router hands the request to `simplify`. One entry serves every artifact kind because a cut follows a responsibility across those kinds, and separate entries would treat each other's material as a reason to keep their own.

Write-time necessity stays with `development-standards`, whose necessity test now names tests, lint rules, comments, and documents; cleanup is the same test applied to existing material. Source comments were the one surface without an owner and get a reference under `simplify`.

An explicit cleanup request authorizes the supported removals, where the earlier method returned every result as a read-only recommendation; a request for an audit, an assessment, or a comparison stays read-only. The user judges business expectations and acceptance, so a cut needs independent evidence and stays unmade without it. Layers are judged top-down (intent, tests, code, lint rules, comments and explanatory documents) so that lower-layer material is evidence of what exists and the layer above decides whether it stays. A reason found only in the implementation is recorded as inferred, which lets later evidence revise it, while a choice the user fixed changes through its owner.

Activation uses the host-neutral `explicit` mode with a description marker and body guard; the shared `disable-model-invocation` frontmatter stays unsupported.

## 2026-10-17 — Scope Contracts, Selection Probes, And Inventory Consolidation

`skills-routing/references/routing.toml` becomes a version 2 scope contract: clusters of neighboring Skills, each with a distinguishing question, and handoffs that name the receiving Skill, method reference, or no Skill (`none`) instead of the confusable candidates. Trigger cases, positive phrasings, lexical hints, support routes, and the routing and composition tables are removed. Native admission belongs to descriptions and bodies, explicit admission to the activation mode and description, and session selection rules to `routing.md`; body exclusions name the same receivers as the scope contract. Paired selection probes move to the uninstalled `tests/fixtures/selection-probes.toml` maintenance corpus, whose checks cover identifiers and targets only.

Activation modes are defined independently of hosts. Codex projects them through `allow_implicit_invocation`, and other hosts rely on description markers and body guards. The Claude visibility constant and the empty `manual-tool` category are removed. `sync-truth` and `close-change` become native, the router no longer depends on every Skill through `semantic_requires`, and a composition Skill that is not an evaluator needs a composer other than the router.

`git-worktrees` becomes the optional worktree-isolation reference of `implement-change`, `smart-squash` is retired, and `codex-session-recovery` moves to the personal `agent-skills-local` repository. The new native `skill-authoring` Skill owns discovery-surface and admission-boundary authoring and absorbs the former skill-authoring reference of `development-standards`. Retired installed IDs need explicit removal.

## 2026-10-07 — One Authored Tree And Explicit Installation

`skills/<public-id>/` is the only authored and installable Skill tree. Instructions, references, scripts, assets, and provider metadata are edited directly there; the public inventory retains useful activation and semantic checks. The former nested source tree, flattening, generated index, source map, and mirror-parity checks are removed. Architecture diagrams remain generated views of the product contract.

Installed Skills are independent copies. Source edits, Git updates, generation, and checks do not refresh global content; explicit installation or update does. Prefer the existing `npx skills` manager for platform handling. Links between host discovery and a managed installed copy remain valid; links back to the active development checkout do not. Local-path installs refresh through another explicit add, remotely tracked installs use the manager's update operation, and retired owned IDs need explicit removal. Preserve unrelated installed Skills.

Optional plugins retain their own managed installation lifecycle and must satisfy the same separation. The repository's plugin-registration helpers do not provide a general copy/update command. This decision replaces live checkout links (2026-08-20) and generated distribution (2026-08-07 and 2026-08-28). The semantic-only product boundary below remains in force.

## 2026-08-28 — Portable Semantic Skills Only

### Decision

This repository owns provider-neutral semantic Agent Skills, declarative authoring contracts, static conformance, stable documentation, and optional plugin manifests. It owns no workflow engine, artifact validator, task graph compiler, mutable execution ledger, provider adapter, actor or model binding, attempt scheduler, or replay protocol.

The active coding agent owns request interpretation, Skill selection, sequencing, evidence judgment, conditional review, finding adjudication, and the final response. Review runs only for explicit intent, an applicable repository or approved-scope rule, or an evidence-backed risk or uncertainty judgment. Standalone review starts from the supplied bounded target without synthesizing upstream work; evaluators remain read-only and the calling agent owns any accepted repair.

### Consequences

- Public Skill IDs remain stable and portable across compatible agent products.
- Mechanically enforced workflow behavior belongs outside this repository and is neither imported nor named as a dependency.
- Repository scripts validate only authored inventory, metadata, reference closure, documentation, and ordinary code quality.
- Earlier runtime, provider-binding, generated lifecycle, fixed phase, workflow-mode, and mandatory-review decisions are superseded. Their historical detail is retired to `$AGENT_ARCHITECTURE_DIR/archived/agent-skills/plans/`, outside current product truth; only active change bundles remain under `$AGENT_ARCHITECTURE_DIR/docs/plans/skills/`, registered in that domain's index.
