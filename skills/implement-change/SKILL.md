---
name: implement-change
description: "Implement an authorized bounded change—including multi-file, multi-repository, or operational updates under settled contracts—or an approved plan through verification, conditional review, and repair. Undecided goals belong to design-change; unresolved ordering or coordination belongs to plan-change."
---

# Implement Change

Complete the user's authorized outcome with the smallest durable change. `development-standards` owns the baseline for necessity, impact-based authority, retained-data protection, and proportionate evidence.

## Use This Skill When

- an explicit bounded user request or approved plan authorizes repository mutation
- implementation, verification, conditional review adjudication, and bounded repair need one semantic owner

A bounded request is sufficient authorization for implementation. Undecided goals, boundaries, or acceptance go to `design-change`; unresolved ordering, cross-actor coordination, or authority gates go to `plan-change`.

## Preconditions

- Establish the objective, allowed surfaces, protected behavior, acceptance evidence, and known user changes from the approved plan when present, otherwise from the request and applicable project contracts. Resolve discoverable facts directly in the authorized workspace.
- Inspect `git status --short` and preserve unrelated existing work.
- Apply the active repository's and host's authority boundaries together with `development-standards`: execute through the authorized delivery endpoint—honoring upfront user approvals that clear known gates—without pausing between internal phases or handing back solvable prerequisites.

## Goals, Discretion, And Continuity

Main goals, necessary conditions, user-fixed technical choices, exclusions, explicit user-fixed checks, and inviolable boundaries bind. Plan approval binds required outcome and boundary acceptance at the delivery endpoint; model-inferred task splits, ordering, guards, compatibility machinery, and local proof methods stay revisable within that intent under existing approval. Authorized best-effort secondary work may be adapted or omitted on evidence while the main goal continues, with the discretion and its effect recorded; a required result keeps its label and oracle.

Continue autonomously until every requested part of the authorized outcome is delivered or a real boundary stops it. Status notes, completed milestones, remaining work, and non-blocking recommendations travel in the same turn with the next ready action (or with a supported worker-wait yield when only running workers remain), while work independent of a pending user answer continues. After the user answers a blocking decision, resume the original authorized task immediately; when a later instruction changes task authority, reconcile it into one current account in the authorized plan record (`plan-change` delivery reference). Before ending, compare the actual result and evidence against every requested item. Host interruption, user cancellation, or an explicit caller budget ends work as `blocked` with the remainder named.

During long tasks keep the objective, current result, remaining work, real blockers, and effective authority recoverable at milestones and handoffs. `plan.md` is an authorization, boundary, and handoff record; transient step tracking lives in working context or the host's passive task list, and `plan.md` changes only for an explicit authority, scope, or decision change or a handoff or terminal summary. Completion is the main agent's judgment from actual results and evidence.

## Checkout And Concurrent Work

- Continue in the current checkout when uncommitted files are this task's own material or unrelated non-overlapping changes; keep unrelated edits out of this task's changes and any authorized commit.
- When existing edits overlap the intended write set, inspect their content and ownership, preserve compatible work, and resolve genuine conflicts before writing; a reset, stash, or overwrite requires its owner's agreement.
- Detect concurrency from the user's statement, host task evidence on the same checkout, or unexpected drift (including shared generated outputs and Git index or ref changes). Read and reconcile drift under existing goals and authority; for isolated host candidates, follow the host's apply and refresh path.
- Read [Worktree Isolation](references/worktree-isolation.md) only when the task needs its own Git worktree (explicit request, repository rule, required branch state, or a conflict the current checkout cannot absorb).

## Implementation, Verification, And Completion

Work toward a thin real path with useful local feedback first; for replacements, follow `references/replacement-and-cutover.md` in `development-standards`. Local investigation, glue, ordinary tests, same-task repair, and files the change causally requires are implementation work.

- **Scope and root cause:** Inspect the smallest current surface needed. For a bug fix in shared behavior, trace the symptom to the contract owning the invariant; fix shared invariants at the shared owner and keep caller-specific rules at their boundary. Make the smallest cohesive edit that advances required behavior.
- **Reproduce and test proportionately:** For non-trivial behavior changes or bug fixes, exercise the affected contract and sibling paths with an existing check or narrow reproducer (capturing before-state evidence when practical). Add a persisted regression test when requested, required by repository policy, or needed for a specific failure existing checks miss.
- **Prune unnecessary additions:** When finishing a slice or assessing delegated output, keep each new abstraction, guard, test, fixture, and doc that protects a required outcome, and fold or delete the rest—including unnecessary scaffolding a plan or review proposed. When supporting work grows while product behavior stalls, simplify or remove that mechanism before piling on repairs. Broader cleanup uses `simplify`.
- **Verify once for the whole change:** Apply `development-standards` (Verification And Review). Required outcome acceptance, exclusions, and explicit user-fixed checks bind; pick the lowest-cost sufficient local proof for the actual diff, skipping redundant intermediate simulations when deterministic checks plus authorized real-path verification already prove the boundary. Batch related edits before repeating checks, reuse still-valid worker or prior results, and run integration or full suites at useful joins for broad impact, explicit delivery rules, or unresolved uncertainty. Report what actually ran and any unverified runtime gap when a check only parsed syntax or failed to start.
- **Admit defects selectively:** Admit discovered issues that the change caused or that demonstrably block the authorized outcome; report unrelated existing failures separately.
- **Review and repair conditionally:** Invoke `review-change` only when a trigger in `review-change` holds; otherwise close on verification. Adjudicate findings and repair accepted defects with [Focused Implementation Repair](references/repair-loop.md), rerunning only evidence invalidated by the repair.
- **Release resources and finish:** Before completion, [release any task-owned worktrees](references/worktree-isolation.md#clean-up-and-repair) (including delegated ones) and verify removal or report what remains and why. Complete when the authorized objective, delivery endpoint, necessary verification, and accepted findings are satisfied.

## Delegation And Profiles

Read [Delegated Execution](references/delegated-execution.md) before slicing work, dispatching or continuing a worker, coordinating peers, or recovering a failed invocation. The main agent judges delegation economics, assigns work, tracks overall progress, and owns scope control, verification strategy, final acceptance, and the final response.

Optional execution and thinking profiles are provider-neutral hints; concrete model bindings and capability adaptation belong to the host, and an absent mapping falls back to a compatible default or local execution. Preserve an explicit user choice of model or thinking level through ephemeral invocation parameters; durable route config changes only under separate authority.

## Recovery

- `fix-forward` is the default: preserve evidence, diagnose the observed failure, repair within scope, and rerun the owning oracle.
- `stop-and-diagnose` preserves current state and stops further mutation when continued mutation would compound uncertainty.
- `guarded-rollback` runs only under an approved exact trigger, target, and rollback verification, with evidence that rollback is safer than forward repair.

## Outcomes

- `ready`: the authorized delivery endpoint is reached, required verification passes, and no accepted finding remains. Disclose authorized secondary tradeoffs when main goals hold, and report completed local work honestly when a downstream step stops on an explicit boundary (`needs-decision: authority`) or missing external capability (`blocked`).
- `needs-decision`: qualified as `plan` (approved scope, order, or verification is insufficient), `design` (evidence invalidates an approved design boundary), or `authority` (next step crosses an explicit boundary or risks unapproved irreversible impact), after finishing independent authorized work. Include evidence, a recommendation, and what each answer changes.
- `blocked`: a required prerequisite, evidence source, or capability remains unavailable after diagnosing and working through ordinary obstacles (retrying transient errors, fixing calls, or using an available fallback), diagnosis yields no new evidence with no in-scope path left, or work stopped on cancellation or an explicit budget. Name the actual reason, what was tried, and the remaining work; distinguish environment or harness defects (missing tool, broken credential, silent tool failure, without exposing secret values) from task-logic failures so later maintenance can fix the environment directly.

Report what changed, the evidence, and material limits or unfinished work; include review or repair conclusions when they affect acceptance, and report only actions actually performed.
