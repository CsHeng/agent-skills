---
name: plan-change
description: "Create a requested or policy-required plan, or resolve genuinely open execution ordering, cross-actor coordination, verification strategy, or authority gates. Approved plans and contract-conforming changes go directly to implement-change; undecided goals or boundaries belong to design-change."
---

# Plan Change

Turn settled intent into a practical route to the user's outcome so a fresh executor knows what success means, why the approach is worthwhile, what authority exists, and what decisions remain open. `development-standards` applies from the first task: name the current need before adding a mechanism, compatibility obligation, verification lane, or task.

## Use This Skill When

- the user requests an implementation plan, or repository policy requires one for that change class
- execution ordering, cross-actor coordination, oracle strategy, authority gates, delivery endpoints, or recovery arrangements remain genuinely unresolved under existing contracts and runbooks

Implementation requires authority beyond the plan artifact. An unresolved material design decision goes to `design-change`.

## Planning Criteria

- **Ground in verified current state:** Read the request, relevant design decisions, and enough implementation truth to identify the user-visible result. Confirm each existing path, schema key, consumer, and owner the plan cites against current source before finishing, and mark new target paths as proposed.
- **Bind intent; leave means revisable:** Preserve the user's goal, explicitly fixed choices, real acceptance, and safety and authority boundaries; treat model-derived guards, compatibility machinery, task splits, and local proof routes as revisable under `development-standards`. Keep a simpler in-scope route open when it preserves required behavior, and carry operating and maintenance rationale for migrations (`skills-routing:language-selection` owns language-move benefit judgment).
- **Front-load a thin real path:** Identify cohesive outcomes, real dependencies, and owners, putting an early thin real business path first with only its genuine prerequisites ahead of it. Size task IDs to the change and name paths and assets for domain responsibility.
- **Separate real gates from executor work:** Name only genuine unresolved owner decisions, external access blockers, or explicit repository or user boundaries under `development-standards`; leave discoverable facts, generated artifacts, and routine prerequisites to the executor. State the useful delivery endpoint while respecting explicit narrowed scopes.
- **Specify verification at two levels:** Separate binding outcome and boundary acceptance at the delivery endpoint from revisable candidate local proof methods (fast unit or schema checks, existing owner suites, optional reproducers); a small plan may name outcome acceptance alone. Reuse deterministic checks plus authorized real-path verification rather than adding redundant simulations. Read `references/oracle-selection.md` in `skills-routing` when the oracle is open and `testing-strategy` when coverage or lanes need design; recompute checks when a mechanism is removed.
- **Plan recovery and initial dispatch:** Plan recovery for actual risky transitions before the affected operation, normally fix-forward (`references/replacement-and-cutover.md` in `development-standards`). From known facts, make the first useful local action or parallel assignments decidable ([Delivery And Delegation](references/delivery-and-delegation.md)); implementation adapts splits to actual state, and only a goal or boundary conflict reopens planning.
- **Review conditionally and finish cleanly:** Check the route for omitted outcomes, unnecessary mechanisms, and real blockers. Invoke `review-change` only when a trigger in `review-change` holds; adjudicate findings and rereview only affected or still-uncertain decisions. For a plan-only request, distinguish plan completion from execution readiness and name missing prerequisites or pending user decisions; when planning arose inside already-authorized work, start the first ready task in the same turn.

## Task Boundaries And Evidence

Judge a proposed preparation task by the next result it enables or the concrete harm it prevents; otherwise move it to a later join, reuse an existing capability, or omit it. Split work where outcomes can be accepted or blocked independently; keep related implementation, tests, feedback, and repair together when they form one useful slice.

Task IDs preserve continuity across decomposition changes: the parent may correct model-inferred splits, merges, dependencies, or order within the user's goal and authority, while an explicitly user-fixed restriction binds. Evidence invalidating a material premise returns `needs-decision: design`, while a simpler implementation of the same goal proceeds within the plan.

When delegated implementation is planned, record known inputs, repository owners, initial write regions, shared-resource constraints, verification, and any real integration join. Use [Delegation Profiles](references/delegation-profiles.toml) when expressing an optional execution or thinking preference; concrete scheduling, workspaces, route bindings, and capability adaptation belong to the host.

## Plan And Handoff

Use the project's declared document owner and make the plan and its necessary inputs accessible to the next executor, including uncommitted or out-of-checkout material. Keep a compact current account of the outcome, rationale, user-fixed constraints, covered authority, real dependencies, required acceptance versus candidate proof methods, ownership, and remaining decisions, with safe references in place of secret values. `plan.md` is an authorization, boundary, and handoff record that downstream implementation edits only for an explicit authority, scope, or decision change or a handoff or terminal summary.

## Outcomes

- `ready`: the requested plan and any required review are complete; name an approval only when one is actually outstanding
- `needs-decision`: qualified as `design` when a material goal or boundary is unresolved, or `user` when a specific user or external prerequisite blocks the affected action
- `split-scope`: the proposed milestone does not form a coherent execution package

A plan describes authority; trusted approval grants it. A planning decision that arose during authorized work resumes that work in the same turn once resolved.
