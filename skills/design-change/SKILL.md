---
name: design-change
description: "Resolve material design decisions or produce a requested change design. Use when goals, boundaries, ownership, compatibility, or acceptance are undecided; settled changes—even across multiple files or repositories—go to implement-change, and open execution ordering or coordination goes to plan-change."
---

# Design Change

Resolve the decision needed to achieve the user's outcome with a maintainable solution, or document established decisions when a design artifact is requested. Judge options by useful behavior and the operating, deployment, and maintenance burden they leave behind, with `development-standards` as the baseline.

## Use This Skill When

- the user explicitly requests a design artifact
- a material decision about goals, non-goals, acceptance, ownership, compatibility, or recovery remains genuinely undecided

Resolve one newly exposed boundary conflict and return to the original task. A request to document settled decisions authorizes no implementation. When the outcome is settled and only the evidence that would prove it is open, use `references/oracle-selection.md` in `skills-routing`. When the user asks to grill, stress-test, harden, challenge, or interrogate a design or plan, read [Stress-Test Mode](references/stress-test-mode.md).

## Outcomes And Constraints

Start with the user's problem, the behavior that would resolve it, and the constraints that protect a real interest. Before proposing a mechanism, compatibility promise, or verification requirement, establish the current need and compare its total maintenance cost with a simpler way to meet it. Separate those requirements from the model's proposed means, and read [Goal Alignment](references/goal-alignment.md) when a goal-means mismatch, material tradeoff, acceptance ambiguity, authority gap, or clarification question needs resolution.

Design the target state. Replacement, cutover, dual-running, and rollback follow `references/replacement-and-cutover.md` in `development-standards`; a design-only request authorizes neither route's execution.

## Design Criteria

- **Ground in project truth:** Establish enough current truth to explain the problem and the useful delivery endpoint at the depth the decision needs; keep a design-only request design-only. When the host supports peer messaging, parallel research and review agents may exchange relevant evidence directly while you keep design decisions (`references/delegated-execution.md` in `implement-change`).
- **Compare options by maintenance burden:** Weigh viable options—including keeping the current implementation or making a smaller change—against the outcome and long-term maintenance cost. Unless the user fixed the library or standard-library choice, select the dependency boundary directly (`references/dependency-selection.md` in `development-standards`): default to a mature community library or framework for non-trivial general capabilities and use the standard library directly for small self-contained operations. Stop investigating once the choice is supported; compose `architecture-patterns` for a material persisted architecture boundary.
- **State decisions and leave local means open:** Record the chosen behavior, material reasons, selected libraries with the capability boundary each owns versus local domain code, protected boundaries, ownership, and the evidence that distinguishes success from failure. Add compatibility or recovery machinery only for an actual consumer, state transition, or failure.
- **Size the artifact and review conditionally:** Write a reviewable artifact at the level of the decision in the project's document owner (a small design may be a few connected paragraphs). Invoke `review-change` only when a trigger in `review-change` holds; adjudicate findings, repair accepted defects, and recheck affected evidence. In the closing response, distinguish a supported design from execution readiness and name any material missing or unverified prerequisite.

## Artifact Guidance

Make the outcome, current truth, user-fixed constraints, chosen approach and rationale, selected libraries with their capability boundaries, ownership, necessary acceptance, and delivery endpoint easy to find; include non-goals, recovery, review conclusions, or unresolved approval where they help an executor. Mark user-fixed intent that should outlive this change (durable outcomes, preferences, rationale, and still-tempting rejected alternatives) separately from one-change detail so `sync-truth` can promote it at delivery. Preserve known facts that affect feasibility or protected boundaries in the artifact or an accessible owner record, with safe input references in place of secret values and supplied facts distinct from assumptions. Use a diagram when relationships, ownership, or state transitions are clearer visually, and follow declared document ownership and `organize-docs` prose conventions.

## Authority And Outcomes

Design records settled intent and boundaries; execution follows the active repository's, host's, and `development-standards` authority boundaries. Reconsider a settled framework choice or maintenance horizon only when new evidence invalidates a material premise; a requested broader simplification assessment uses `simplify`.

- `ready`: the requested design and any required review are complete; name an approval only when one is actually outstanding
- `needs-decision`: qualified as `design` when a material design decision remains unresolved, or `user` when a user or external decision blocks the affected action
- `split-scope`: the proposed milestone does not form a coherent change

An explicitly requested design ends at its requested endpoint. A design decision made during already-authorized implementation resumes that work in the same turn once resolved.
