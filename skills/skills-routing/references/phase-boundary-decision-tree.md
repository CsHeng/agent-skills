# Context Transfer Guidance

Choose how to carry context across work boundaries from actual context state, next-step needs, active executors, and host capability while keeping lifecycle authority with the active workflow.

## When To Choose A Context Operation

Evaluate context transfer whenever context pressure, a completed phase, a cross-host handoff, or an independent delegation slice warrants it. A completed analysis, design, planning, implementation, verification, or review phase is a natural checkpoint alongside mid-phase pressure. Same-task repair, follow-up, and reuse of a still-valid executor normally continue in place while context remains viable.

## Context Options By Actual State

Select the option that fits current state and host capabilities:

- **Continue in place:** Keep the current session when upcoming work relies on decisions, rejected alternatives, or causal reasoning from this conversation and context remains viable.
- **Start fresh:** Begin clean when prior work is irrelevant to the next task and durable results already live in repository truth, recording any unresolved decision, verification state, or recovery boundary first.
- **Portable handoff:** Create a compact handoff when context must move across harnesses, repositories, directories, colleagues, or separately resumed side tasks.
- **Policy-permitted delegation:** Delegate a bounded slice when the active skill or approved execution policy permits it and the slice can finish within the existing scope, authority, and oracles (`implement-change/references/delegated-execution.md` owns delegation slicing and authority).
- **Compact as fallback:** Compact relevant context when it must stay available, continuing in place is unviable, and starting fresh or handing off fits poorly. Compaction replaces primary history with a lossy secondary source.

## Payload Ownership

When handing off or compacting, follow the payload priority in `memory-boundary.md`: preserve the user's objective, effective approvals, modified files, verification state, active executors, and open boundaries.

## Boundaries

- Express each choice semantically; the host decides how to continue, reset, hand off, delegate, or compact.
- Keep lifecycle transitions with their workflow owners; this guide selects a context operation only.
- Retain current context while it remains viable or while unresolved decisions still lack durable owners.
- After compaction or recovery, reconcile live state under `memory-boundary.md` and resume the active work directly.
