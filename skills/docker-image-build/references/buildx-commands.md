# Buildx Commands

Keep builder selection, local verification and publication separate. Adapt these Bash examples to the project's approved context, platform set and output. Prefer its existing wrapper when it implements the same boundaries.

## Select The Builder

List builders before changing anything. Check the current default (marked `*`), the selected worker, supported platforms and cache usage. Inspection and disk usage can start a stopped worker; follow [Builder Lifecycle](builder-lifecycle.md) before resuming one.

```bash
set -euo pipefail
docker buildx ls
```

For an existing builder set `BUILDER` to its name. Only when the listing confirms the intended local builder is absent and creation is authorized, create it separately:

```bash
docker buildx create --name "${BUILDER:?}" --driver docker-container
```

Let creation errors propagate. Scope later commands with `--builder` rather than changing the ambient default.

```bash
docker buildx inspect "${BUILDER:?}"
docker buildx du --builder "$BUILDER"
```

## Build Locally

Set `NATIVE_PLATFORM` to one requested platform supported by the local runtime and `LOCAL_TAG` to a task-owned local reference. Start the loaded image with the project's smoke test.

```bash
docker buildx build --builder "${BUILDER:?}" --progress=plain \
  --platform "${NATIVE_PLATFORM:?}" -t "${LOCAL_TAG:?}" --load .
```

For a local multi-platform artifact, set `PLATFORMS` to the requested list (for example `linux/amd64,linux/arm64`) and `OCI_TAR` to a new file under the task's scratch directory. Use a driver that supports OCI export.

```bash
docker buildx build --builder "${BUILDER:?}" --progress=plain \
  --platform "${PLATFORMS:?}" --output "type=oci,dest=${OCI_TAR:?}" .
```

## Publish

After explicit authorization for the registry image and tag, set `IMAGE_REF` to that reference and `PLATFORMS` to the single target or full requested list. Use the same verified inputs as the local build.

```bash
docker buildx build --builder "${BUILDER:?}" --platform "${PLATFORMS:?}" \
  -t "${IMAGE_REF:?}" --push .
docker buildx imagetools inspect "$IMAGE_REF"
```

## Release Resources

When this task started a reusable local builder and the last owner is finished, stop it while retaining its bounded cache. For a disposable builder created solely for this task, remove it instead after verifying no other consumer is using it.

```bash
# Reusable, task-started local builder:
docker buildx stop "${BUILDER:?}"
```

```bash
# Disposable, exclusively task-owned builder:
docker buildx rm "${BUILDER:?}"
```
