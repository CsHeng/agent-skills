---
name: skills-routing
description: "Select and compose skills when coding-task ownership is unclear or skill-selection guidance is requested. Also resolve open choices about implementation language, ad hoc tools, or verification methods, and guide session and recovery boundaries. Established workflows, settled methods, and routine commands proceed directly."
---

# Skills Routing

Resolve the question that is actually open. A request that explicitly names or confidently matches another skill goes directly to it; this skill supplies a method library and a tie-breaker. Settled language and verification choices, routine commands, and ordinary cleanup stay with the current task.

## Read Only The Relevant Branch

A workflow may read a method reference directly without reselecting its primary skill.

| Open question | Read |
| --- | --- |
| Which skill owns an ambiguous request, or how should skills compose? | [Skill Selection](references/routing.md) and [Scope Contracts](references/routing.toml). |
| Which existing code, comments, tests, lint rules, or documents can disappear, or should a bespoke mechanism be replaced? | `simplify`, an explicit Skill that the user's request for that cleanup or audit selects. |
| Which language fits new persisted code or an authorized migration? | [Language Selection](references/language-selection.md). |
| Which ad hoc CLI or command composition fits a non-trivial task? | [Tool Selection](references/tool-selection.md); nested interpreters and mutation safety in [Ad Hoc Command Composition](references/adhoc-command-composition.md). |
| Which kind of executable evidence would establish the required outcome? | [Oracle Selection](references/oracle-selection.md). |
| How should I write or assess tests, revise expectations, or verify applied changes against desired state? | Read `testing-strategy` within the owning workflow. |
| How should recalled facts, compaction, or a handoff preserve the current task? | [Memory And Recovery](references/memory-boundary.md); [Context Transfer](references/phase-boundary-decision-tree.md) when choosing whether to continue, reset, hand off, delegate, or compact context. |
| Does an ambiguity need clarification, or how does an explicit preference apply? | `references/goal-alignment.md` in `design-change`. |

## Keep The Current Owner And Authority

Reply composition follows `output-styles`; method references contribute decisions and evidence without an extra phase or approval gate. Recovery reconciles actual changes, the current goal and approval baseline, unadjudicated reports, and any still-valid executor; the current workflow and approvals remain in force, and raw sessions remain subject to workspace and permission checks.
