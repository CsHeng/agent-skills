---
name: sync-truth
description: "Update stable project docs and durable facts to match verified behavior and user-fixed intent when requested or part of an approved change. Restructuring docs ownership or layout belongs to organize-docs; read-only explanation belongs to analyze-project."
---

# Sync Truth

Update long-lived project truth from verified change evidence, and keep the user's intent for that behavior where future maintainers will find it.

## Use This Skill When

- a verified change has real truth impact and the user request or approved change scope authorizes the documentation mutation
- stable documentation or durable operational facts need alignment with the implementation
- a delivered change rests on user-fixed intent, preferences, or rejected alternatives that so far live only in a stage record or the conversation

Read-only project explanation goes to `analyze-project`, implementation review to `review-change`, closure without truth updates to `close-change`, auditing or wrapping up a conversation to reconcile landed work, Open Questions, and conflicts to `reconcile-session`, and restructuring of documentation ownership, layout, or search boundaries to `organize-docs`.

## Workflow

1. For a direct request, take the user’s stated decisions from the conversation and verify behavior against the project. When `implement-change` calls, reuse its verified results and approved scope. Distinguish intended, implemented, and deployed behavior in either case.
2. Find the owner of each changed fact and rewrite the affected passage in place. Search for the previous rule and its effects in current guidance and still-open work, including plans outside default search. Replace superseded instructions and acceptance criteria within scope; preserve surviving conditions, approval limits, and dated evidence.
3. Promote the durable intent behind that behavior to the same stable owner: the outcomes, preferences, and rationale the user fixed, and any rejected alternative that remains tempting, stated so a later change can tell when it is reopening a settled choice. Use the applicable user decisions and approved design, keeping intent distinct from agent-chosen means. A choice that binds several components or products becomes a decision record through `organize-docs`.
4. Compose `organize-docs` when ownership, truth roots, search boundaries, stage placement, canonical terminology, or prose structure need adjustment, or when stable decision truth is created, promoted, superseded, compacted, or retired.
5. Check whether a reader following any affected current entrypoint could still act on the old rule. Resolve remaining conflicts within scope and report any outside it. Verify affected links, commands, generated references, terminology, and repository checks; state the result and evidence.

## Rules

- Update facts from evidence, and record a goal, discretion, or boundary mismatch as a finding for the decision that owns it (`development-standards` Goals, Discretion, And Risk).
- Promote only intent the user stated or approved; keep inferred preferences, one-change execution details, and review exchanges in their appropriate historical context.
- Record external paths, secrets, settings contents, or transient machine state only when the user named them a durable public contract.
- Documentation authority covers documentation only.
