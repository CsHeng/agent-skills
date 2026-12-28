---
name: review-change
description: "Review one bounded design, plan, or implementation target; return evidence-backed candidate findings and one verdict; the caller owns target mutation and any missing lifecycle work. An explicitly requested interactive grill or stress test of a design or plan belongs to design-change."
---

# Review Change

Review exactly one supplied target and leave repair judgment with the calling agent. `development-standards` applies from the start: a review judges whether proposed mechanisms and verification are necessary for the user's outcome as well as whether required behavior is missing.

## Use This Skill When

- `design-change`, `plan-change`, or `implement-change` requests a bounded review of a current artifact or a targeted rereview of a repair
- the user directly asks to review a specific design, plan, diff, or implementation slice

A standalone review needs only a bounded target and a review question. An explicit request to grill, stress-test, or challenge a design interactively uses `references/stress-test-mode.md` in `design-change`.

## When Review Runs

Callers invoke review when it is explicitly requested, an applicable repository rule requires it, or concrete boundary or behavioral uncertainty justifies it: security, retained state, concurrency, protocol compatibility, or cross-owner contract changes. A low-risk, contract-conforming edit verified by deterministic owner checks completes on the caller's self-check. Review directly when the target is small or delegation is unavailable; one independent reviewer suits a non-trivial target with material uncertainty.

Use the matching target reference—[Design Checks](references/design.md), [Plan Checks](references/plan.md), or [Implementation Checks](references/implementation.md)—for target-specific criteria. A delegated reviewer receives only the bounded brief, stays read-only, and returns candidate findings; the caller owns delegation, lifecycle sequencing, repairs, and scope, and an independent reviewer stays separate from the worker.

One invocation evaluates its supplied target once; the caller decides whether evidence or a rule needs another. A narrow deterministic repair whose direct check passes closes on the caller's verification; a justified rereview focuses on the repair, affected boundaries, and unresolved findings, prefers the original reviewer when the host can continue its context and target (supplying the previous result, the exact delta, parent dispositions, and the remaining question), and takes a fresh reviewer for a changed material boundary, deficient prior coverage, or an explicit independent-review request. Prior adjudications stand while their evidence applies; a new regression requires current evidence. The reviewer stays separate from the worker across rounds.

## Bounded Brief

- the user's required outcome in one sentence, then the target class and objective
- goals, non-goals, acceptance criteria, and any authorized best-effort discretion
- exact artifact, diff, or changed files and current candidate identity
- declared verification and evidence for that candidate, including gaps or invalidated results
- allowed supporting files, each with a reason and a genuinely accessible source or bounded excerpt

Supply accessible review context; a bare commit identifier or a path outside the evaluator's readable snapshot requires supporting material: provide the exact diff and necessary blobs or confirm a bounded history-reading capability, supply review rules through accessible files, and deliver the changed delta explicitly on follow-up. When a capability is unavailable, the parent supplies the material or reviews directly, naming the actual reviewer and input. Return `needs-decision` when the target is missing or cannot be bounded.

## Candidate Findings

Ask first whether each proposed mechanism or acceptance condition is necessary for the outcome under `development-standards`: flag unnecessary scaffolding or gates to remove or collapse. Then check for omitted main goals, required oracles, and real boundaries: explicit user requirements, consumer or protocol contracts, security and retained-state protections, and authorized real-path verification bind. Read `testing-strategy` when assessing tests, changed expectations, or coverage gaps. Flag secondary targets raised into gates, required results dropped under best-effort language, or deleted oracles.

Each material candidate states its evidence and location, its causal connection to the target, the violated requirement or correctness risk, its consequence and confidence, and the smallest in-scope repair when one exists. For a diff target, a blocking finding is caused or newly activated by that diff; for a whole-artifact target, defects anywhere in the artifact are in scope. Limit blocking findings to supported issues in scope; report a critical out-of-scope security or data-loss risk for a decision while keeping repair authority unchanged. Review evidence supports a review pass; execution success reports execution status.

## Verdict

Return findings first, ordered by severity, then one verdict and the verification gaps:

- `pass`: no material causally bound finding remains, including when authorized secondary tradeoffs are disclosed and the main goals hold
- `needs-fixes`: one or more supported findings have an in-scope repair
- `needs-decision`: evidence or authority outside the review boundary is required, architecture intent must change, or scope or acceptance conditions are insufficient; say which
- `split-scope`: the supplied target cannot remain one bounded review surface

The caller adjudicates each candidate as accepted, rejected, deferred, or escalated with a reason, and the owning workflow judges deliverable readiness; a `pass` contributes review evidence to that readiness judgment.
