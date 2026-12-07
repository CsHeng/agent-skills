---
name: herdr-handoff
description: "Use only when the user asks to hand an established plan to another main coding agent through Herdr App/Core, with a named or inherited agent, model, and thinking level, which then owns the work through delivery. Returning the result to the current main for review rounds belongs to herdr-delegate; plain window or terminal control belongs to herdr-core."
---

# Herdr Handoff

Transfer an established plan to another main coding-agent session: main A is the current session and main B receives the plan and owns it to completion. Compose the separately installed `$herdr-core` for operations and `$implement-change` for B's work. Proceed when the user explicitly requests this workflow; ordinary implementation and native subagent delegation stay with `implement-change`. Each main owns its native subagents and their configured routing.

## Inputs And Defaults

- Target: a new Core terminal, or an existing agent or terminal the user names. Create or arrange an App pane, tab, or space only when the request includes visible UI.
- Agent, model, and thinking level: when the user names none, inherit A's own combination, the same CLI, provider and model, and thinking level. Resolve A's actual current values from the host, and report any value that cannot be resolved. An explicit agent, model, or thinking choice replaces only that part; resolve it through the selected CLI's current options and report an unsupported request; persistent client settings remain unchanged. These settings describe B's main invocation only; B's native subagents keep their configured routing unless the user selects otherwise for them.
- Plan: the current conversation's established plan unless the user supplies another.
- Permissions: use the selected CLI's native skip-permission or allow-all mode within the established task's authority. Requesting a handoff authorizes direct execution of that task, so no plan-approval exchange is added; project-specific gate instructions travel with the plan. A blocked dialog still requires judgment about its actual question.

## Make The Records Self-Contained

B must be able to finish from accessible records alone, because a one-way handoff has no return path for clarification. Before handing off, write into the plan, design, or another accessible project record whatever B needs that lives only in this conversation: decisions and their rationale, user-fixed constraints, essential facts discovered so far, and the current authority for commit, push, publication, or other gated actions. Follow the fresh-main handoff guidance in `references/delivery-and-delegation.md` of `plan-change`. The supplied plan must be accessible and contain the decisions needed for execution.

## Prepare Main B

Read `$herdr-core` and the current `hc --skill`; for requested window operations also read `herdr-app --skill`. These installed manuals own current arguments and operational behavior; the selected coding agent's current guidance owns its launch, permission, model, and thinking options. `hc` runs, addresses, reads, messages, waits on, and cleans up terminals; `herdr-app` owns visible windows and layout. `$HC_TERMINAL_ID` (for example `t1`) is a Core terminal address, distinct from an App pane ID.

Default to the current checkout. Use a worktree for an actual isolation need or explicit request through `references/worktree-isolation.md` in `implement-change`.

Use the named existing session after inspecting its identity and state with `hc get` and `hc read`, or start B interactively with `hc run --bg`, a useful unique name, the intended working directory, and the resolved main settings and permission mode. Supply the first task at launch. Choose a template only when it preserves those settings and main ownership; otherwise use the selected CLI directly. Codex launches include `--no-daemon`.

A one-way B must survive A's exit: for a Core-launched B use `--outlive-parent` at launch, or another supported independent lifetime. For an existing B verify its lifetime before transferring ownership. An App pane alone does not remove Core parent-lifetime coupling.

When the user requests visible UI, inspect `herdr-app ls`, `status`, and `commands`, map the chosen terminal to actual pane/space/tab IDs, and use explicit targets. An already launched B can be shown through `terminal.keep` with its Core address. Preserve the caller's focus with `focus: false` where supported; restore only a focus move this invocation caused, respecting intervening user navigation. Record which terminal and UI resources this invocation created or reused.

## Hand Off

Send B a compact brief that invokes `$implement-change`, points to the plan records, and states ownership:

> Use `$implement-change` to implement this established plan: [plan reference]. The plan and its linked records hold the outcome, rationale, constraints, and current authority. You own implementation, verification, any review the plan or project policy requires (your native subagents may perform it), repair, and the gated actions the plan authorizes. Record the terminal status in the plan and report the result in this session. Your main model and thinking settings apply to this session only; subagents keep their configured routing.

When `herdr-delegate` composes this Skill, it replaces the ownership and lifetime decisions with its own: B returns for A's review, and A keeps acceptance and gated actions.

Inspect the launch result's `first_message.sent` and B's state to confirm delivery and that B started the task. If delivery failed or is uncertain, use `hc get` and `hc read`, resolve readiness, and send only after checking whether the brief arrived. For an existing session wait for readiness before `hc send`. Core send/wait timeouts use seconds. A timeout is an observation point while B may still be running.

When startup is blocked, read the dialog and resolve only what the plan and existing authority settle, using the selected CLI's permission mode where appropriate. An actual missing decision goes to the user; `hc send --force` is not a blanket approval bypass.

## Finish

Report B's Core terminal address and name, any requested App target, its native session identity where exposed, the agent, model, and thinking level used and whether each was inherited, the plan reference, and the independent lifetime established. A one-way handoff ends here: B owns completion and review, and its terminal and requested pane stay available for the user. Clean only abandoned startup resources this invocation owns; commit, worktree deletion, and installation follow their respective user authorization boundaries.
