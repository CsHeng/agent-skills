---
name: close-change
description: "Judge whether a verified change is ready for handoff, merge, release, or cleanup, or whether an explicitly guarded recovery action may proceed. Not for reporting an implementation run's own outcome, which implement-change owns, or for read-only branch facts, which analyze-project answers."
---

# Close Change

Decide whether a bounded change is complete for the requested close purpose.

## Use This Skill When

- implementation and required verification are complete
- the user wants an explicit handoff, merge, release, cleanup, or closure judgment

Discovering a missing review, truth sync, or authority at closure produces the matching `needs-` outcome. Reconciling a current or referenced conversation into verified work, Open Questions, truth updates, and conflicts goes to `reconcile-session`, and a standalone request to remove, prune, or repair a Git worktree uses `references/worktree-isolation.md` in `implement-change`.

## Closure Judgment

1. Confirm the requested close purpose and the evidence relevant to it.
2. Check implementation outcome, verification, the implementation review when one was required, accepted-repair evidence, truth-sync status, and any explicitly requested external action.
3. Distinguish completed work from any downstream or external step that was not performed, naming the delivered version, any authorized secondary tradeoff with its reason and impact, and what remains unverified.
4. Apply the active repository's and host's authority boundaries together with `development-standards`: execute already-covered close steps through the requested endpoint without re-asking, and pause only when a step would cross an explicit boundary or risk irreversible damage (`needs-decision`), or lacks required capability or evidence (`blocked`).
5. Return `closed` only when all evidence required for the purpose is current for the specified version and endpoint; otherwise name the smallest owning gap. Allow `closed` with disclosed authorized secondary tradeoffs when the main goal and approved acceptance hold; an affected production action that was not performed leaves that endpoint incomplete.

Judge delivery by current evidence for the specified version at the requested endpoint, keeping any unrequested history or external changes out of scope.

Account for active delegated work, unintegrated results, pending review or repair, and task workspaces still needed; mark owned execution resources as reclaimed, retained for a stated need, or unresolved. The implementation owner performs cleanup of resources it owns; closure gains no mutation authority over user branches or other workspaces.

## Outcomes

- `closed`: the requested change boundary is complete for the stated purpose
- `needs-implementation`: implementation or verification remains incomplete
- `needs-review`: a required bounded review is absent or unresolved
- `needs-truth-sync`: stable truth still needs an authorized update
- `needs-decision`: the requested close action needs user or external authority
- `blocked`: required evidence or capability is unavailable

Closure establishes readiness at the requested endpoint; follow active repository, host, and `development-standards` boundaries for any remaining delivery or cleanup step.
