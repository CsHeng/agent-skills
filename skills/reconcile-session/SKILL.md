---
name: reconcile-session
description: "Use when the user explicitly asks to review, wrap up, or reconcile a current or referenced conversation against repository truth: verify what actually landed, consolidate agreed-but-unimplemented items into Open Questions, sync verified session-only facts into docs, and surface conflicts. Syncing docs for one known verified change belongs to sync-truth; judging merge or release readiness for one change belongs to close-change."
---

# Reconcile Session

Reconcile conversation intent and claims against actual code or read-only live state and repository documentation, leaving one accurate account of landed work, Open Questions, durable truth, and unresolved conflicts.

## Use This Skill When

- the user names `reconcile-session`, or asks to wrap up, review, or audit a long or multi-topic current conversation against the repository
- the user opens a fresh session and asks to audit a referenced conversation ID or transcript path for resolved goals, unfinished consensus, drift, or mutual misdirection against repository or live state

Proceed on an explicit user request for conversation review or wrap-up. Updating stable docs for one known verified change goes to `sync-truth`, judging merge, release, or closure readiness of one bounded change goes to `close-change`, answering current repository facts without a conversation audit goes to `analyze-project`, and preserving active-task context across compaction or handoff uses `references/memory-boundary.md` in `skills-routing`.

## Scope And Authority

Match mutation depth to the user's request within the repository's write boundaries:

- **Wrap-up or reconciliation request** (naming `reconcile-session`, or asking to wrap up, merge Open Questions, or sync repository docs): apply uncontested verified documentation updates and Open Question consolidations directly, validate affected boundaries, and hold genuine conflicts or suspected drift read-only for user decision.
- **Audit or drift-check request** (asking to inspect a conversation, check whether goals were met, or look for misdirection without requesting edits): keep the repository untouched and return the reconciliation report.
- **Documentation-only mutation boundary:** session reconciliation covers Open Questions and documentation truth within scope; code, configuration, or live-environment repairs go to `implement-change` only when the current request also authorizes them.

## Evidence And Workflow

1. **Bind the conversation source and repository owners.** For the active session, inspect the conversation timeline together with `git status` and `git diff`. When the user references another session ID, host name, or transcript path, read [Session Sources](references/session-sources.md) to extract the active branch and chronological user decisions read-only. Locate the target repository's stable truth roots, stage plan roots, and Open Questions owner (`AGENTS.md`, `README.md`, `docs/README.md`, `docs/architecture/open-questions.md`, or the repository's equivalent section) before classifying items.
2. **Separate intent from verified state.** Take the user's latest unrevoked statements in the conversation as the source of intent and authorization, and take repository code, configuration, and cheap read-only runtime checks (when accessible and relevant to the claim) as the source of actual state. Verify every "done" claim—whether stated by an agent or by the user—against code, diffs, or read-only live evidence before counting it as implemented.
3. **Classify and act through the three-way matrix.** Compare conversation intent and claims against actual state and existing repository docs or contracts:

| Conversation intent or claim | Code or read-only live state | Stable docs and contracts | Action |
| --- | --- | --- | --- |
| Agreed and implemented | Verified present | Stale or missing from docs | Update stable docs and durable rationale through `sync-truth`, composing `organize-docs` when ownership, headings, anchors, or layout change (or propose the update on a read-only audit) |
| Agreed direction or deferred choice | Unimplemented | Absent, or written prematurely as active rule | Demote premature current-state claims to target blueprints or Open Questions, and merge into the repository's Open Questions owner |
| Claimed done in conversation | Missing or partial | Old state or prematurely updated | Report the execution gap at the top of the reply, and align documentation strictly to verified state |
| Conversation assumption, local fix, or proposal | Unchanged or tactical patch | Contradicts an untouched repository contract or ADR, or conflicts across turns without an explicit override | Hold conflicting files read-only; present the session turn, `path:line` contract citation, observed state, and options for user decision |

4. **Consolidate Open Questions cleanly.** Discard mid-session hypotheses that later turns corrected; when a rejected alternative remains a tempting recurring trap, record one concise negative guardrail in its stable owner under `references/decision-record-lifecycle.md` in `organize-docs`. In the repository's Open Questions owner, merge and rewrite overlapping entries, remove questions verified as resolved, preserve each entry's non-authorization boundary, and distinguish **agreed direction pending authorization or scheduling** from **genuinely undecided options** (routing execution-ready work to an active stage `plan.md` where the repository separates plans from `open-questions.md`, or labeling both states explicitly where one section holds them).
5. **Validate modified documentation.** When files change, run the repository's applicable checks, verify relative links and heading anchors across touched Markdown files (especially after rewriting Open Question headings), and run the prose and boundary checks owned by `organize-docs`.

## Reply Structure

Synthesize one self-contained reply following `output-styles`:

- Lead with any verified execution gap (items claimed done that remain incomplete) or blocking conflict.
- **Verified implemented work:** group confirmed changes by architectural boundary or affected surface with verification evidence and owning file links, allowing the user to spot local tactical fixes that drift from the broader design.
- **Consolidated Open Questions:** summarize the merged unimplemented items, separating agreed directions awaiting execution from undecided design choices.
- **Truth sync and conflicts:** list documentation updates and premature-promotion rollbacks applied (with check results), followed by any read-only conflicts or suspected misdirection awaiting the user's decision.
