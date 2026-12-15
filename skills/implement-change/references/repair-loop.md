# Focused Implementation Repair

Read this when verification exposes an in-scope defect or a bounded review returns causally supported findings. A repair is bounded by its objective, scope, authority, and acceptance evidence.

## Adjudicate Findings First

When the host supports peer messaging, an author paired with a reviewer adjudicates evidence-backed findings within its brief and escalates matters that need the assigner under [Delegated Execution](delegated-execution.md). The implementing caller adjudicates findings from its own review, and the assigner adjudicates findings escalated or routed to it for acceptance or coordination. Before related repair, record each disposition as a plain word with its reason: accepted; rejected because there is no causal link to the change, the defect is pre-existing and does not block delivery, it is out of scope, or the evidence is insufficient; deferred to a named follow-up; or escalated as a design or plan decision. The approved objective and authority set the scope. A prior disposition stands while its evidence applies to the current version; evaluate new regressions against current evidence.

Before treating an unavailable gate as a completion blocker, identify the approved outcome or changed behavior that needs it; prepare obtainable prerequisites within existing authority and keep genuine capability gaps visible. Obtain the required positive evidence, including after a negative preflight.

## Repair

1. Connect the failure to the authorized acceptance baseline. Admit it when evidence shows it blocks the authorized outcome or necessary correctness or safety within the chosen design and authority. When the selected mechanism produces a growing repair stream, or review rounds keep finding defects inside supporting test, fixture, or simulation scaffolding, evaluate deleting or simplifying that mechanism before polishing it. A worker diagnoses and repairs ordinary local failures within its brief without returning each red-green iteration.
2. Diagnose the smallest supported cause. Combine accepted findings that share it, preserve unrelated user changes, and modify only authorized surfaces. For delegated follow-up, prefer the original valid worker through the host's continuation path; [Delegated Execution](delegated-execution.md) covers the incremental brief and capability failures.
3. Complete related repairs, remove mechanisms they made unnecessary, and rerun the checks the repair invalidated; add coverage for newly affected behavior and reuse unaffected results. Correct a mistaken or over-specified assertion from actual requirements and consumer evidence while keeping verification of the required outcome; a self-invented test or earlier model-declared check list is revisable, and a genuinely required result keeps its oracle.
4. Judge the current version with evidence that covers the repaired result, including its final exported candidate when the host uses one for an isolated workspace; continue diagnosis after subsequent failures. The main agent judges acceptance from the integrated result and its evidence.
5. Close a narrow deterministic repair on the caller's direct check of the diff (dead scaffolding deleted, a path, import, assertion, or schema field fixed) when it changes no broader design assumption. Request targeted rereview when the repair changes a premise the prior review relied on, an independent boundary question remains, or an applicable rule requires it, bounded to the repair and unresolved findings.
6. Complete when applicable evidence supports the authorized outcome and accepted findings are resolved. Disclose authorized secondary tradeoffs and unrelated existing failures separately; assess narrower evidence against the behavior it covers.

## Stop For The Actual Blocker

- Contradictory acceptance, an invalid design premise, or a scope or dependency change beyond the executor's discretion: preserve evidence and return `needs-decision` qualified as `plan` or `design`, leaving the approved baseline unchanged.
- Missing authority, input, or environment capability: return `needs-decision: authority` or `blocked` with the exact gap. Independently completable work proceeds; report the whole task as unfinished. After the user answers, resume the original repair.
- Repeated diagnosis with no new evidence and no reasonable in-scope path: return `blocked`, stating what was tried, excluded, and still missing.
- User cancellation or an explicit invocation time, call, or resource budget: obey it and return `blocked` with current evidence and remaining work.

The reviewer stays read-only; the implementing author owns in-brief repair and the assigner decides whether the assignment continues. Progress and evidence may be recorded; goals, non-goals, authority, dependencies, and acceptance change only through their owner. If a secondary adaptation would make a later production action exceed the approved boundary, pause that action and continue independent authorized repair.
