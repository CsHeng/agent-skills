---
name: implement-change
description: "Implement an authorized bounded change—including multi-file, multi-repository, or operational updates under settled contracts—or an approved plan through verification, conditional review, and repair. Undecided goals belong to design-change; unresolved ordering or coordination belongs to plan-change."
---

# Implement Change

Complete the user's authorized outcome with the smallest durable change. `development-standards` owns the baseline for necessity, impact-based authority, retained-data protection, and proportionate evidence.

## Use This Skill When

- an explicit bounded user request or approved plan authorizes repository mutation
- implementation, verification, conditional review adjudication, and bounded repair need one semantic owner

A bounded request to make the change is sufficient; respect any narrower endpoint the user sets. Undecided goals, boundaries, or acceptance go to `design-change`; unresolved ordering, cross-actor coordination, or authority gates go to `plan-change`.

## Preconditions

- Establish the objective, protected behavior, scope, and acceptance from the current request, approvals, and project contracts. Reuse investigation from design and planning while its premises hold; check for drift and resolve gaps directly.
- Inspect `git status --short` and preserve unrelated existing work.
- Apply the active repository's and host's authority boundaries together with `development-standards`: execute through the authorized delivery endpoint—honoring upfront user approvals that clear known gates—without pausing between internal phases or handing back solvable prerequisites.

## Goals, Discretion, And Continuity

Keep required results, user-fixed choices and checks, applicable standards, exclusions, and safety and authority boundaries intact. Within them, adapt the approach, files, order, division of work, and local proof to the evidence. Report material tradeoffs, including the effect of adapting or omitting authorized best-effort work.

Advance each authorized result as its own inputs become ready, even when another is blocked. Settle shared decisions with the affected owners and run independent work in parallel when useful. A stable target can support review or verification while other work continues. Join where a decision or check needs the combined result.

Continue autonomously through every requested part. Pair progress notes, milestones, and non-blocking recommendations with the next ready action in the same turn, or a supported wait when only running workers remain. Resume affected work when a blocking decision is answered; reconcile changed authority in the authorized plan record (`plan-change` delivery reference). Before ending, compare results and evidence against every requested item. Host interruption, user cancellation, or an explicit caller budget ends work as `blocked` with the remainder named.

During long tasks keep the objective, current result, remaining work, real blockers, and effective authority recoverable at milestones and handoffs. `plan.md` is an authorization, boundary, and handoff record; transient step tracking lives in working context or the host's passive task list, and `plan.md` changes only for an explicit authority, scope, or decision change or a handoff or terminal summary. Completion is the main agent's judgment from actual results and evidence.

## Checkout And Concurrent Work

- Continue in the current checkout when uncommitted files are this task's own material or unrelated non-overlapping changes; keep unrelated edits out of this task's changes and any authorized commit.
- When existing edits overlap the intended write set, inspect their content and ownership, preserve compatible work, and resolve genuine conflicts before writing; a reset, stash, or overwrite requires its owner's agreement.
- Detect concurrency from the user's statement, host task evidence on the same checkout, or unexpected drift (including shared generated outputs and Git index or ref changes). Read and reconcile drift under existing goals and authority; for isolated host candidates, follow the host's apply and refresh path.
- Read [Worktree Isolation](references/worktree-isolation.md) when the task needs its own Git worktree (explicit request, repository rule, required branch state, or a conflict the current checkout cannot absorb), or read its [Clean Up And Repair](references/worktree-isolation.md#clean-up-and-repair) section for a standalone request to remove, prune, or repair an existing worktree.

## Implementation, Verification, And Completion

Work toward a thin real path with useful local feedback first; for replacements, follow `references/replacement-and-cutover.md` in `development-standards`. Local investigation, glue, ordinary tests, same-task repair, and files the change causally requires are implementation work.

- **Scope and root cause:** Inspect the smallest current surface needed. For a bug fix in shared behavior, trace the symptom to the contract owning the invariant; fix shared invariants at the shared owner and keep caller-specific rules at their boundary. Make the smallest cohesive edit that advances required behavior.
- **Reproduce and test proportionately:** For non-trivial behavior changes or bug fixes, exercise the affected contract and sibling paths with an existing check or narrow reproducer (capturing before-state evidence when practical). Read `testing-strategy` before writing or changing tests, fixtures, assertions, or expected results, and when verifying convergence after applying desired state. Add a persisted regression test when requested, required by repository policy, or needed for a specific failure existing checks miss.
- **Prune unnecessary additions:** When finishing a slice or assessing delegated output, keep each new abstraction, guard, test, fixture, and doc that protects a required outcome, and fold or delete the rest—including unnecessary scaffolding a plan or review proposed. When supporting work grows while product behavior stalls, simplify or remove that mechanism before piling on repairs. Broader cleanup uses `simplify`.
- **Verify once for the whole change:** Apply `development-standards` (Verification And Review). Required outcome acceptance, exclusions, and explicit user-fixed checks bind; pick the lowest-cost sufficient local proof for the actual diff, skipping redundant intermediate simulations when deterministic checks plus authorized real-path verification already prove the boundary. Batch related edits before repeating checks, reuse still-valid worker or prior results, and run integration or full suites at useful joins for broad impact, explicit delivery rules, or unresolved uncertainty. Report what actually ran and any unverified runtime gap when a check only parsed syntax or failed to start.
- **Admit defects selectively:** Admit discovered issues that the change caused or that demonstrably block the authorized outcome; report unrelated existing failures separately.
- **Review and repair conditionally:** Invoke `review-change` only when a trigger in `review-change` holds; otherwise close on verification. Adjudicate findings and repair accepted defects with [Focused Implementation Repair](references/repair-loop.md), rerunning only evidence invalidated by the repair.
- **Release resources and finish:** Before completion, [release any task-owned worktrees](references/worktree-isolation.md#clean-up-and-repair) (including delegated ones) and verify removal or report what remains and why. Complete when the authorized objective, delivery endpoint, necessary verification, and accepted findings are satisfied.

## Delegation And Profiles

The main agent keeps sight of the user's goal and owns assignments, verification strategy, acceptance, and the final response. Keep meaningful progress visible so the user can steer. Read [Delegated Execution](references/delegated-execution.md) when choosing assignments, briefing or continuing a worker, coordinating peers, or recovering a failed invocation.

Optional execution and thinking profiles are provider-neutral hints; concrete model bindings and capability adaptation belong to the host, and an absent mapping falls back to a compatible default or local execution. Preserve an explicit user choice of model or thinking level through ephemeral invocation parameters; durable route config changes only under separate authority.

## Recovery

- `fix-forward` is the default: preserve evidence, diagnose the observed failure, repair within scope, and rerun the owning oracle.
- `stop-and-diagnose` preserves current state and stops further mutation when continued mutation would compound uncertainty.
- `guarded-rollback` runs only under an approved exact trigger, target, and rollback verification, with evidence that rollback is safer than forward repair.

## Outcomes

- `ready`: the authorized delivery endpoint is reached, required verification passes, and no accepted finding remains. Disclose authorized secondary tradeoffs when main goals hold, and report completed local work honestly when a downstream step stops on an explicit boundary (`needs-decision: authority`) or missing external capability (`blocked`).
- `needs-decision`: qualified as `plan` (a necessary coordination or verification decision remains open), `design` (evidence invalidates an approved design boundary), or `authority` (next step crosses an explicit boundary or risks unapproved irreversible impact), after finishing independent authorized work. Include evidence, a recommendation, and what each answer changes.
- `blocked`: a required prerequisite, evidence source, or capability remains unavailable after diagnosing and working through ordinary obstacles (retrying transient errors, fixing calls, or using an available fallback), diagnosis yields no new evidence with no in-scope path left, or work stopped on cancellation or an explicit budget. Name the actual reason, what was tried, and the remaining work; distinguish environment or harness defects (missing tool, broken credential, silent tool failure, without exposing secret values) from task-logic failures so later maintenance can fix the environment directly.

Report what changed, the evidence, and material limits or unfinished work; include review or repair conclusions when they affect acceptance, and report only actions actually performed.
