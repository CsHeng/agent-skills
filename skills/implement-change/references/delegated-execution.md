# Delegated Execution

Assign complete local outcomes so the main agent can focus on decisions that affect the whole.

## Choose A Cohesive Slice

At equal quality, favor the route to earlier delivery within the user's limits. Delegate a useful outcome when parallel progress or keeping substantial investigation and repair in a separate context justifies briefing, coordination, integration, and the report retained by the parent. Isolation can pay off even when execution is sequential.

Choose from the evidence already in hand. If a key fact is missing, pursue the next useful action or delegate a substantial investigation. Keep tightly coupled work with one owner across authorized files and repositories, including the local checks and repairs that make the result usable.

Run independent assignments in parallel when their shared decisions are settled and writes and resources can be coordinated. Account for shared generators, registries, fixtures, ports, and external state as well as files. Identify who will integrate the results.

## Async And Explicit Joins

Use actual completion evidence, distinguishing submission, snapshots, integration, and acceptance. Act on each usable result as it arrives and continue independent work. When only running work remains, keep the task open and use a supported wait, or yield with what is awaited if the host resumes on completion.

Read-only review needs a stable target; coordinate concurrent writers to preserve the version being reviewed.

## Dispatch Brief

Give a fresh executor the context its decisions need. Keep simple briefs short. Draw on the design, plan, and current evidence as applicable:

- the result, its role in the larger goal, required acceptance, protected behavior, non-goals, and any authorized secondary tradeoffs;
- the decisions and rationale already established, usable findings and their baseline, open choices, and accessible sources for detail;
- actual authority and access, initial write regions, environment and resource constraints, caller limits and priorities, local checks and any assigned broader verification;
- for cooperating owners, who owns which decisions, writes, and shared resources, what each can consult on demand, which changes call for action by whom, and what needs the assigner.

When delegating test design, changes to checks, or verification review, name the protected behavior and the source of the expected result in the brief. Direct the worker to read `testing-strategy` or supply the relevant guidance if it is unavailable.

Supply relevant excerpts or readable references for inputs the executor may lack, including decisions in the original conversation and materials outside its workspace. Share only what the recipient is allowed to see.

A brief conveys existing authority. Distinguish likely files from explicit restrictions and actual grants. Adjust ownership within those limits. If necessary work exceeds a child's grant, an authorized assigner can cover it or change the assignment through the host.

## Peer Coordination

Send evidence directly to the owner who needs to act when permissions allow. Exchange questions and findings in either direction while the next exchange can change a decision or advance the work. Leave routine progress available for observation and return completion through the normal result.

Resolve choices within the assignment. Take unresolved decisions to the nearest owner who can make them, with the relevant evidence. The assigner handles gaps in ownership; the main agent involves the user when their decision is needed. Agent messages convey information or direction, never user approval or additional access. An assigner can grant only access it holds.

A reviewer stays read-only. When paired with an author, send findings directly to the author for repairs within the brief. Return any requested verdict and evidence to the assigner for adjudication.

When writers share a workspace, use the brief and available messages to agree who owns each file and shared resource, and keep changes attributable. If a writer fails or is stopped, confirm it has stopped, then revert only its attributable changes; leave changes of unclear authorship in place and raise them to the assigner.

## Local Feedback And Return

An implementation owner carries the result through investigation, implementation, local feedback, and in-scope repair. Keep working details and ordinary retries local. Use [Focused Implementation Repair](repair-loop.md) for defects.

The main agent coordinates integration, cutover, and broader verification for the combined change; workers execute those only when assigned. A source-only worker returns usable capability and explicit gaps; the main agent owns deployment qualification. Retain product guards only for actual input, authority, or safety boundaries; report live authority and evidence gaps to the assigner. The main agent judges whether each gap blocks cutover or can be checked afterward, reusing applicable local evidence.

Return the conclusion, material tradeoffs, checks and outcomes, known problems, and gaps. Point to evidence needed for the next decision. The main agent inspects the underlying detail where a critical decision depends on it or claims conflict or lack support. Reuse traceable findings while their premises hold and verify affected combinations and any missing acceptance evidence on the delivered version.

## Isolated Workspaces

When an isolated workspace yields a candidate, return its snapshot or diff identity with matching evidence; commits require their own authority. The assigner integrates through the host in time for dependent work and delivery, batching independent candidates when useful. Review when warranted. Before resuming a sibling after integration, check its baseline and refresh through the host when needed. Reconcile drift within existing authority and recheck affected behavior. If the host uses worktrees, the assigner owns [their release](worktree-isolation.md#clean-up-and-repair) when the assignment ends.

## Same-Task Continuation

The assigner determines when the logical assignment ends. Prefer the original worker for an accepted in-scope defect or answered clarification when its context, workspace, permissions, and route remain valid and the host supports continuation. After a reload or compaction, recover the assignment and its existing results through the host before creating a replacement. After a blocking question is answered, resume the original authorized assignment. Classify a coordination question by its actual authority and recovery needs. Worker self-repair and exchanges across calls are different capabilities.

Before continuing, use current host evidence to reconcile the previous result, actual baseline and drift, pending reports, permissions, and available executor. Coordinate other changes before allowing writes. When a baseline changes or files overlap, read the changes, retain compatible work, reconcile through an authorized supported path, and verify the affected integration. Raise conflicts that cannot be settled safely within existing authority to the assigner.

An incremental brief normally supplies the existing task/result reference, current baseline, adjudicated findings or answered question, concrete error evidence, allowed repair, and expected return. Keep original non-goals, acceptance, main goals, and authorized discretion intact. Keep scope changes explicit and authorized; reopen settled findings on new evidence and raise matters that need the assigner's decision.

Use a new executor when the task is unrelated, state cannot safely continue, capability or route is unavailable, or persistent misunderstanding leaves no useful progress. Identify continuation, migration, branching, and reconstruction honestly; identify a bounded summary rebuild as reconstruction. Preserve a user-selected route and use a suitable executor for each repository and role. A task may span repositories when its access grants cover them. Reviewer continuity is evaluated through `review-change`; independent review requires an independent reviewer.

Use only the host's supported continuation and state checks. Use the host's actual running-child steering capability. If continuation is unavailable, state the limitation and choose an authorized local or reconstructed path; report the runtime requirement as undelivered.

## Invocation Recovery

Classify the observed failure before changing execution ownership:

| Evidence | Response inside existing authority |
| --- | --- |
| Invalid parameters or admission rejection before child startup | Correct the supported call and resubmit when useful; choose implementation ownership based on the actual failure. |
| Child safety refusal or tool misuse | Inspect the actual permission boundary; correct safe misuse within the guard and existing authority. |
| Environment, capability, or route failure | Resolve the concrete prerequisite when authorized; otherwise report the affected step and preserve explicit route requirements. |
| Incomplete final report | Reconcile real output and state; obtain missing evidence through an available supported path. |
| Conflict in shared edits or an isolated source export | Pause affected writes, reconcile current ownership and changes, and invalidate evidence whose coverage changed. |
| Result violates acceptance | The assigner adjudicates the defect; continue a bounded worker repair or choose justified local takeover without weakening the oracle. |

Local takeover or re-slicing is legitimate when the task does not fit, capability is unavailable, coordination costs outweigh value, diagnosis has no useful next step, or an explicit budget is reached. Record the actual reason and remaining work. Report fallback and actual results, preserve acceptance, and base parent acceptance or takeover on explicit decisions and evidence.
