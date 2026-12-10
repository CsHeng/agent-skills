# Model Prompt Guidelines And Cross-Model Steering

Read this reference when writing or revising Skill instructions that shape completion boundaries, stop conditions, assumption rules, approval boundaries, verification requirements, code-change stance, delegation rules, or output style, or when auditing instructions for model-generation drift.

## Contents

- [Official Vendor Guidelines](#official-vendor-guidelines)
- [Two Observable Reading Failure Modes](#two-observable-reading-failure-modes)
- [Cross-Model Authoring And Unhobbling Rules](#cross-model-authoring-and-unhobbling-rules)
- [Dual-Reader Review Scan](#dual-reader-review-scan)

## Official Vendor Guidelines

- **OpenAI:** [Using the Latest Model (GPT-6.2 Astra and Sol)](https://developers.openai.com/api/docs/guides/latest-model) and [Prompt Engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) cover writing style, self-contained final answers, autonomous task completion, reasonable reversible assumptions, reusing existing repository logic, focused regression testing, human-readable code, and prefix-cache stability.
- **Anthropic:** [Claude Prompting Best Practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2), [Prompting Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5), [Prompting Claude Sonnet 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5), and [Skill Authoring Best Practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) cover effort calibration, completing multi-step tasks through ordinary tool obstacles, keeping caution scoped to real risks, code-ownership framing effects, subagent cost expectations, natural prose aims, self-contained reports for low-context readers, and append-only history for preserved thinking.
- **Google Gemini:** [Prompt Design Strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies), [Gemini Thinking](https://ai.google.dev/gemini-api/docs/thinking), [Latest Gemini Models](https://ai.google.dev/gemini-api/docs/models), and [What's New in Gemini 4 Hydrogen](https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-hydrogen) cover direct instructions, consistent XML or Markdown delimiters, placing long context before the final task instruction, controlling reasoning cost through `thinking_level`, and steering agentic decomposition, adaptability, persistence, risk assessment, and ambiguity handling.

## Two Observable Reading Failure Modes

The same Skill text can be misread in two opposite ways depending on the model, effort level, and task shape (keep dated model-family attributions in evaluation records rather than hard-coding them as permanent traits):

- **Over-literal checklist reading:** treats an unmarked list as a mandatory preflight, a numbered workflow as an immutable script, a broad caution as an approval gate, a status taxonomy as a required output template, or an unqualified test/modularity rule as a mandate for extra helper layers and oversized suites.
- **Under-bounded gist reading:** ends a turn at a natural pause (announcing the next step, offering to continue, listing non-blocking decisions, or reporting a milestone), skips secondary parts of a multi-part request, writes clipped prose under hard word limits, or performs unrequested refactors when told it owns the entire codebase.

Write each rule so that literal compliance and gist-level reading converge on the same engineering action.

## Cross-Model Authoring And Unhobbling Rules

When authoring or revising a Skill, apply these principles while keeping each runtime rule at its single owning Skill:

- **Bind the outcome and finish line; leave means revisable.** Write rules that bind observable results, user-fixed choices, and real safety and authority boundaries while leaving agent-inferred steps, task splits, and local proof methods revisable (`development-standards`, `plan-change`). Use numbered steps only when order or completeness truly matters; express judgment tasks as goals, constraints, and completion criteria.
- **Close discretionary mid-task stops.** In workflow Skills (`implement-change`), define when a turn may pause while ready authorized work remains: only for a decision that blocks remaining work or an unapproved irreversible or external action, alongside normal completion, explicit budgets, cancellation, or a host-supported yield while awaiting workers. Require progress notes, completed milestones, and non-blocking recommendations to travel in the same turn with the next ready action, and require a final completeness check against each part of the request.
- **Distinguish ordinary obstacles from `blocked`.** Have execution rules (`implement-change`) require diagnosing and working through ordinary obstacles (retrying a transient error, fixing a call, or using an available fallback) before reporting `blocked`.
- **Specify reversible assumptions vs blocking questions.** Have clarification rules (`design-change/references/goal-alignment.md`) instruct the agent to make a reasonable, reversible assumption for minor ambiguity, state it in one line when it affects the result, and continue, asking only when answers would materially change the goal, external behavior, retained state, or authority.
- **Use impact-based authority instead of verb checklists.** Keep standing-permitted versus gated action lists in repository `AGENTS.md`, host permissions, and project records; portable Skills apply the single impact-based boundary in `development-standards` (continue through authorized goals and upfront approvals; pause only when the next action alters the goal, risks unapproved irreversible state or external damage, or crosses an explicit boundary).
- **Scope code ownership to the requested change.** State that the user owns business intent while, within the requested change, the agent owns technical selection, reusing existing abstractions, and cleaning up code made obsolete by that change (`design-change`, `development-standards`, `references/dependency-selection.md`). Avoid claiming global repository ownership beside minimal-diff rules; route separate cleanup ideas to a closing line and repo-wide cleanup to `simplify`. Default to mature community libraries for non-trivial general capabilities (recording the library's capability boundary) and the standard library for small self-contained operations.
- **Pair a real verification floor with targeted test additions.** In verification rules (`implement-change`, `testing-strategy`), require running an existing check or reproducer that exercises changed runtime behavior (reporting what ran and any behavioral gap if only syntax was checked), while adding a persisted regression test only when requested, required by repository policy, or needed for a specific failure existing checks miss.
- **Express output style as reader-first aims.** In presentation rules (`output-styles`), ask for a self-contained final reply written for a reader who did not watch the intermediate steps, with typical sentence lengths where a needed condition, reason, or consequence outranks the count.
- **Try higher `effort` or better routing before adding prose, and retire stale patches.** Leave effort, thinking levels, sampling parameters, and prefix-cache mechanics to the host and user layers, and keep Skill text free of per-turn volatile values or uppercase boosters (`IMPORTANT`, `MUST`, `CRITICAL`). When work looks shallow, check `effort` or route selection before adding another Skill rule. Keep each model-workaround rule tied to a concrete failure so it becomes a removal candidate on newer models instead of accumulating as permanent patch accretion.
- **Price delegation without imposing mandates.** In delegation guidance (`implement-change/references/delegated-execution.md`), state the parent's coordination cost so workers are used when parallel progress or context isolation justifies it, and surface any caller-supplied limits transparently without inventing artificial caps.

## Dual-Reader Review Scan

When editing behavioral rules in the areas above, check the changed sentences against both reading failure modes:

| Prompt pattern | Over-literal reading risk | Under-bounded gist risk | Portable rewrite |
| --- | --- | --- | --- |
| Unmarked enumeration ("Confirm A, B, C, D, E") | Runs a preflight checklist or interrogates the user on all items | Skims the list and misses the binding constraint | Mark as "those the change touches" or "examples", and state that discoverable facts are read from the workspace |
| Rigid numbered judgment steps ("1..10, jump to step 10") | Executes unnecessary intermediate steps sequentially | Skips steps arbitrarily or stops at a middle step | State binding constraints and completion criteria; keep numbered steps only where order is fragile |
| Open milestone note ("Keep state recoverable at milestones") | Emits a formal status report artifact at each step | Treats the milestone summary as a place to end the turn | State that milestone notes travel in the same turn with the next ready action |
| Hard prose quota ("at most 20 words per sentence") | Chops conditions away from the actions they bound | Produces clipped, unnatural prose | State typical lengths and keep a needed condition, reason, or consequence with its action |
| Broad caution or verb checklist ("ask before touching config" / "list allowed local commands") | Stalls on routine reversible work or misses context-dependent risk | Accumulates caution across turns and asks permission for routine steps | Defer action lists to project/host rules and state the impact boundary: continue inside authorized goals, pause only for unapproved irreversible, external, or boundary-crossing impact |
| Global codebase ownership beside minimal-diff rule ("you own repo maintenance" + "smallest diff") | Spends effort reconciling conflicting rules | Performs unrequested drive-by refactors | Scope agent technical ownership to the requested change and route broader cleanup to `simplify` |
| Broad test mandate ("write regression evidence for sibling paths") | Writes excessive test scaffolding around simple changes | Skips running existing checks at lower effort | Require running an existing check or reproducer that exercises the change, and add a persisted test only for an uncovered failure |
