# Builder Lifecycle

## Locate The State

Trace the job's selected builder through its driver and endpoint to the worker and its state directory. Several builder names can address one daemon; a stable name can also hide a newly created worker. Check worker identity, mounts, effective GC policy and disk usage when reuse across jobs or restarts matters.

- For a shared CI worker, keep state on the platform's declared cache storage across job replacement. Let the platform own its mount, permissions, startup and GC. Keep job worktrees, runner registration and credentials separate.
- For local development, reuse a compatible named builder under its owner's policy. Keep local builds independent of any production builder. A disposable worker needs an external cache only when cross-worker reuse warrants the transfer and retention cost.
- When changing backing storage, check the actual driver and snapshotter under the intended user, filesystem and mount options. Verify reuse on the target across builds and, where persistence matters, a worker restart. Run a comparative benchmark only when it informs a performance decision.

## Bound Growth

Express space in explicit units supported by the deployed BuildKit version. Distinguish the GC reservation (`reservedSpace`), usage target (`maxUsedSpace`) and filesystem free-space target (`minFreeSpace`). Check the effective worker policy: a volume's requested capacity and a GC target are not hard filesystem quotas.

Set size and idle-age rules from the working set and available disk. Check both independently. Use native GC first. If abandoned builders outlive their entrypoint, use an owner-scoped maintenance pass that respects active builds, locks, sessions and debug holds. Escalate persistent pressure or failed cleanup with the owner, usage and remaining space.

Reclaim only authorized, inactive, reproducible cache records on the selected builder. Preserve other owners' state, release artifacts and unique inputs. Avoid global pruning. Follow [Buildx Commands](buildx-commands.md) for inspection and teardown; leave borrowed services as found and release task-owned resources on exit or interruption.
