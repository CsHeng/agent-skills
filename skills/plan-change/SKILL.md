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

- **Ground in current evidence:** Reuse the design's investigation where its premises still hold. Resolve gaps and check for drift in the sources, consumers, and ownership the plan relies on. Distinguish observed inputs from proposed changes.
- **Bind intent; leave means revisable:** Preserve the user's goal, explicitly fixed choices, real acceptance, and safety and authority boundaries; treat model-derived guards, compatibility machinery, task splits, and local proof routes as revisable under `development-standards`. Keep a simpler in-scope route open when it preserves required behavior, and carry operating and maintenance rationale for migrations (`skills-routing:language-selection` owns language-move benefit judgment).
- **Plan by outcome:** Identify what each owner needs to start, with only genuine prerequisites ahead of the first thin business path. Show which results can advance independently and where a shared decision, resource, or check brings them together.
- **Separate real gates from executor work:** Name only genuine unresolved owner decisions, external access blockers, or explicit repository or user boundaries under `development-standards`; leave discoverable facts, generated artifacts, and routine prerequisites to the executor. State the useful delivery endpoint while respecting explicit narrowed scopes.
- **Specify verification at two levels:** Separate binding outcome and boundary acceptance at the delivery endpoint from revisable candidate local proof methods (fast unit or schema checks, existing owner suites, optional reproducers); a small plan may name outcome acceptance alone. Reuse deterministic checks plus authorized real-path verification rather than adding redundant simulations. Read `references/oracle-selection.md` in `skills-routing` when the oracle method is open and `testing-strategy` when designing acceptance checks, coverage, or lanes. Recompute checks when a mechanism is removed.
- **Plan recovery and initial dispatch:** Plan recovery for actual risky transitions before the affected operation, normally fix-forward (`references/replacement-and-cutover.md` in `development-standards`). Give a fresh executor enough evidence to choose the first useful local action or parallel assignments.
- **Review conditionally:** Check the route for omitted outcomes, unnecessary mechanisms, and real blockers. Invoke `review-change` only when a trigger in `review-change` holds; adjudicate findings and rereview only affected or still-uncertain decisions.

## Task Boundaries And Evidence

Judge a proposed preparation task by the next result it enables or the concrete harm it prevents; otherwise move it to a later join, reuse an existing capability, or omit it. Split work where outcomes can be accepted or blocked independently; keep related implementation, tests, feedback, and repair together when they form one useful slice.

Use task IDs where they help preserve continuity as the executor adjusts the split, order, or files. An explicit restriction or actual access grant binds; a planning inventory points to likely work. Revisit a design decision when evidence invalidates its material premise.

Read [Delivery And Delegation](references/delivery-and-delegation.md) for delivery decisions, changes in authority, coordination, or handoff. Use [Delegation Profiles](references/delegation-profiles.toml) for optional preferences; the host owns concrete routing.

## Plan And Handoff

Use the project's declared document owner and make the plan and its necessary inputs accessible to the next executor, including uncommitted or out-of-checkout material. Keep a compact current account of the outcome, rationale, user-fixed constraints, covered authority, real dependencies, required acceptance versus candidate proof methods, ownership, and remaining decisions, with safe references in place of secret values. `plan.md` is an authorization, boundary, and handoff record that downstream implementation edits only for an explicit authority, scope, or decision change or a handoff or terminal summary.

## Outcomes

- `ready`: the requested plan and any required review are complete; name an approval only when one is actually outstanding
- `needs-decision`: qualified as `design` when a material goal or boundary is unresolved, or `user` when a specific user or external prerequisite blocks the affected action
- `split-scope`: the proposed milestone does not form a coherent execution package

When the user asks for a plan alone, deliver it and distinguish plan completion from execution readiness. During authorized delivery, continue with the work each planning decision enables in the same turn.
