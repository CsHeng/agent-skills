---
name: development-standards
description: "Use during design, planning, implementation, and review as the shared baseline for necessary behavior, low maintenance cost, scoped changes, compatibility, dependencies, and proportionate verification. The lifecycle workflow owns routing and the response."
---

# Development Standards

Deliver the user's outcome with the least total implementation, testing, deployment, context, and maintenance burden over the intended lifetime, counting the cost of delayed feedback and delivery. The user owns the business intent, explicit choices, and authority boundaries; within the requested change, the agent owns technical selection, reusing existing abstractions, and cleaning up code or docs made obsolete by that change (broader repository cleanup belongs to `simplify`). Decide what is necessary first: YAGNI before DRY, so an unnecessary responsibility is deleted before shared machinery is extracted, and a mature existing or ecosystem capability is reused before custom infrastructure is built. Durable means maintainable over the declared horizon.

This Skill is the baseline the lifecycle workflow applies from the first design choice through review. The owning workflow keeps the response.

## The Necessity Test

Before adding or keeping a mechanism, compatibility promise, test, lint rule or other verification gate, guard, task, comment, or document, identify in passing the required result, real boundary, or reader decision it supports and the evidence for that claim. Omit it when the goal stays adequately supported otherwise, or when an existing owner already states the same fact. When the decision remains uncertain, run the cheapest targeted investigation that resolves it. Write this judgment out in a reply or artifact only when it changes a decision the user or reviewer weighs. A requested cleanup applies the same test to what already exists through `simplify`.

Ask of a proposed constraint: if a capable implementer chose a different reasonable path that still met the user's goals and safety boundaries, would this constraint stop them? A constraint that would needs a concrete protected interest.

## Business Feedback Before Supporting Machinery

Build a thin real path from a relevant input to the required user-visible result, with only the setup and safeguards that this next step depends on. Run delivery prerequisites before delivery. Protection goes before the operation that threatens protected state. When preparation grows while useful behavior and material uncertainty remain unchanged, simplify, defer, or remove that branch and return to the business path.

Spend judgment on the business rules that distinguish the product; keep simple use cases, generic support work, and local glue direct.

## Precedence

1. The user's current goals, explicit choices, and real repository and safety boundaries. Designs and plans record those decisions; a model-invented method becomes a requirement only when the user fixes it; inclusion or general plan approval leaves that choice open.
2. This necessity and maintenance baseline, applied before methods, task splits, or verification are chosen.
3. The matching language, security, error-handling, architecture, testing, or domain Skill when its boundary is active.
4. The lifecycle workflow, which owns mutation, review, repair, continuation, and close.

## Goals, Discretion, And Risk

- Deliver the main goal, its necessary conditions, user-fixed technical choices, and applicable inviolable boundaries. Judge supporting code, tests, documents, and tooling by how they serve that outcome; treat task completion, language uniformity, line counts, and exhaustive equivalence as proxies for the outcome.
- Add an abstraction, compatibility layer, guard, or gate for a current need. Record hypothetical future consumers, hypothetical concurrency, or accidental edits as possibilities.
- Authorized best-effort secondary outcomes may be substituted, degraded, or dropped during implementation; record the discretion and its effect. Discretion comes from the current request, approved design, or applicable project convention, and a required result keeps its oracle.
- Ordinary bugs, one failed attempt, or unknown feasibility leave a requirement supported; investigate enough to explain a tradeoff.
- Calibrate protective effort to actual exposure, expected loss, and control cost. `security-guardrails` owns security-control calibration; `runtime-diagnosis` owns operational recovery calibration.
- Calibrate protection and pauses to actual impact. Repository `AGENTS.md`, host permissions, and project records own which specific delivery actions are standing-permitted versus gated; Skills apply this impact-based boundary instead of per-verb checklists. Inside an authorized objective—including upfront user approvals that clear known gates through delivery—execute directly to the requested endpoint, resolving routine prerequisites, local tool setup, and causally required repairs along the way while keeping explicitly narrowed requests (such as design-only or source-only) within their scope. Pause only when the next action would alter the goal, risk unapproved irreversible state or external damage, or cross an explicit repository or user boundary, while independent authorized work continues; handing back solvable prerequisites or already-covered work is incomplete execution.
- Protect retained data before threatening operations: a schema migration, batch edit, deletion, key rotation, or backup-format change that can lose retained data or credentials gets a targeted export of the affected slice first, plus a restore-path check when the change touches that path. Other changes apply directly, are checked on the real path, and repair forward.
- Read [Replacement And Cutover](references/replacement-and-cutover.md) when a change replaces a running implementation, version, configuration, or service, or when a proving environment, dual-running period, or rollback path is being considered.

## Evidence Without Extra Machinery

Ordinary local development establishes consistency by reading the current change and rerunning affected checks when relevant facts change. Hashes, checksums, digest manifests, provenance chains, and immutable receipts belong to an actual functional or trust boundary: an existing cryptographic protocol, artifact integrity across a real trust boundary, or a current functional requirement. Evidence is judged by the behavior, inputs, and conditions it covers and an honest result. When simplification is authorized, inherited guards and their tests are reassessed against current needs; a historical plan, test, or implementation shows what exists; current needs determine what continues.

## Scoped Implementation

- Implement requested behavior, approved supporting work, necessary verification, and removal of material made obsolete by this change. Keep the work within that scope; mention a separate worthwhile structural cleanup at the end only when it helps the user, and apply it when the request, plan, or a repository rule assigns it.
- Match established repository structure, naming, style, and ownership unless the approved change replaces them.
- Fail closed on errors that the main goal, a required contract, or a hard boundary depends on; a missing required case is an explicit failure. Make failures of required behavior explicit; classified fallback or degraded mode for a secondary outcome is designed through `error-patterns` when that boundary is active.
- Prefer a clean break over dual-running old and new behavior, and remove imports, variables, helpers, configuration, and documentation the change made obsolete.
- Reuse existing repository functions, types, representations, and APIs when they preserve the behavior callers rely on. Extract new shared machinery only for behavior shared today; a few straightforward lines cost less than premature indirection or a new framework.

## Durability And Experiments

Choose a solution that meets current commitments and can be maintained over the declared decision horizon. A bounded, disposable reproducer or local experiment inside authorized work is a normal implementation method within the existing workflow and authorization, subject to the real access, side-effect, and data boundaries. Learning evidence is distinct from delivered behavior: discard unsafe experimental shortcuts before delivery, and report what a prototype exercised. A shipped temporary mechanism follows [Compatibility And Migration](references/compatibility-and-migration.md).

## Maintainability

- Use names and module boundaries that reveal behavior and ownership. Split a module where responsibility, authority, state, or failure handling actually diverges, and avoid extracting a new single-caller helper, wrapper, or class unless it names a domain concept or isolates one of those boundaries. Prefer human-readable code—clear names, explicit control flow, and few concepts for a maintainer to hold—over dense one-liners, code-golfed expressions, or extra indirection. Create interfaces for proven variation or caller-visible contracts.
- Name repository assets for stable domain concepts or verified behavior from the first write, in files, modules, functions, tests, fixtures, scripts, configuration keys, and environment variables; plan task IDs, stage codes, and review rounds stay in plans and progress records. Genuine domain phases and protocol terms are valid names, and existing compatibility-bound names change only under a scoped migration.
- Let code and names state behavior, and record a choice that reaches across modules with its rationale in the project's decision owner. Keep a source comment for a local reason the code cannot show and a maintainer editing that line needs, such as the failure the obvious alternative causes. Write persisted prose for the current repository state so a reader at `HEAD` can resolve its references and verify its claims; keep current-state explanations and durable decisions, still-valid rejected alternatives, and measured evidence at their owned truth location.
- Code and observed execution establish implemented behavior; documents and diagrams express intent and explain it. Synchronize affected explanations after implementation and review their meaning directly. Actual protocol strings remain code contracts when consumers depend on them.
- Update authored sources before generated projections and regenerate through the repository-owned workflow.
- Validate external input at the owned boundary. Measure before optimizing and tie performance work to an observed bottleneck or explicit objective.

## Verification And Review

- Select evidence from the changed behavior, affected consumers, and real uncertainty. A non-executable change may need only inspection, syntax, link, or structural checks; select tests by the behavior and uncertainty, and exercise a claimed user journey with evidence suited to that journey.
- Use narrow tests, compilation, or reproductions when they guide implementation, and finish related edits before repeating checks that only inform the finished work. The main agent coordinates broader verification and reuses applicable results; a repair invalidates affected evidence; retain applicable prior checks.
- Reproduce bugs or establish equivalent before-state evidence when practical. Classify a failed check before repairing: change-induced defects and demonstrated delivery blockers stay in scope, unrelated existing failures are reported separately, and independent authorized work continues while reproduction is pursued.
- Keep a required outcome and its oracle. When a mechanism is simplified or removed, recompute the verification the remaining outcome needs; tests that only preserved the removed mechanism or an incidental detail go with it when that simplification is in scope, and evidence for real retained-state or recovery boundaries stays. Authorized secondary tradeoffs are disclosed adapted results.
- Review the approved diff, direct dependencies, and executable evidence; track pre-existing or unrelated debt separately.

## References

- [Environment Scope And Temporary Storage](references/environment-and-storage.md): environment inputs, caches, where disposable scratch lives, and the reuse, isolation, builder, and cleanup method for development services a task starts.
- [Local Dependency Selection](references/dependency-selection.md): choosing between existing capability, library, and custom code.
- [Compatibility And Migration](references/compatibility-and-migration.md): public or persisted contracts, retained data, and shipped temporary mechanisms.
- [Replacement And Cutover](references/replacement-and-cutover.md): the single owner of cutover, proving-environment, and rollback doctrine.
- [Quality Gates, Formatting, And CLI Conventions](references/quality-gates-and-formatting.md): repository checks, new gates, formatters, and custom command-line interfaces.
- [Toolchain Baseline](references/toolchain-baseline.md): local toolchain defaults.
- Skill descriptions, admission boundaries, and instruction layout: `skill-authoring` and its `references/instruction-content.md`.
