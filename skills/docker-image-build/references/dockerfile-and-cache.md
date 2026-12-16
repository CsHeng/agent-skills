# Dockerfile And Cache

## Find The Cache That Matters

Identify the expensive step and where it runs. A workflow can restore packages for tests and still download them again during the image build.

| Consumer | Reuse boundary | Evidence |
| --- | --- | --- |
| Runner fetching reusable actions | Runner's action implementation directory | Reuse after runner replacement |
| CI tests and packaging | Job paths restored and saved by the workflow | Restore key, bytes and the tool's actual cache path |
| Dockerfile instruction | BuildKit layer result on a worker or imported from a cache | Step marked `CACHED` with unchanged inputs |
| Package manager or compiler inside `RUN` | Mutable BuildKit cache mount on that worker | A rerun reads prior content and downloads or recompiles less |

Choose compatible cache keys. For CI archives, scope by project, toolchain, platform where relevant and dependency lockfile. Use restore prefixes only for compatible fallbacks. For mutable mounts, keep the ID stable across compatible dependency changes so the tool can fetch just the delta. Separate incompatible targets and trust domains. Cache IDs are names, not access controls: isolate workers and credentials when untrusted jobs could write state later consumed by trusted builds.

## Keep The Right Work Reusable

- Limit the context with `.dockerignore`. Copy dependency manifests and lockfiles before frequently changing sources. Put revision labels, timestamps and build arguments near the first step that needs them.
- For a stable dependency set, a separate install layer can suffice. When the layer often changes, mount the package manager's actual cache directory. Mount it again in later steps that need its contents. Keep required outputs outside cache mounts; any build must tolerate an empty cache.
- For Go, check `go env GOMODCACHE GOCACHE`. For Bun, npm, pip or uv, check the configured package cache and install with the project's lockfile policy. Keep installed runtime dependencies in the image or copy them from a build stage. Use tool-appropriate locking when concurrent writers cannot safely share a mount.
- Distinguish pinned tools from mutable upstream inputs. Supply a fresh version or content digest as an input, refresh just the affected stage, or fetch and compile at the scheduled runtime when freshness is part of the product. Keep rotating upstream results out of the image in that last case.
- Use secret or SSH mounts for authorized build credentials. Keep credentials out of layers, logs, build arguments and exported caches.

For a root-owned Go build stage with the standard cache paths, adapt this fragment to the project and worker. Set `CACHE_SCOPE` to a stable project and toolchain scope. Use the same module mount for both steps.

```dockerfile
ARG CACHE_SCOPE
COPY go.mod go.sum ./
RUN --mount=type=cache,id=${CACHE_SCOPE}-modules,target=/go/pkg/mod \
    go mod download
COPY . .
ARG TARGETOS
ARG TARGETARCH
RUN --mount=type=cache,id=${CACHE_SCOPE}-modules,target=/go/pkg/mod \
    --mount=type=cache,id=${CACHE_SCOPE}-${TARGETOS}-${TARGETARCH}-build,target=/root/.cache/go-build \
    GOOS=$TARGETOS GOARCH=$TARGETARCH go build -o /out/app ./cmd/app
```

## Verify The Claim

Compare the same revision, target, arguments and base digests in separate jobs with plain build progress. Use existing logs or an isolated cold baseline instead of clearing a shared worker. To exercise a mutable mount, change only a source input so compilation runs again, then compare actual compiler work and network transfers. A layer hit skips the tool entirely. Elapsed time alone cannot distinguish cache reuse from a faster upstream response.

Prefer worker-local storage when jobs use one persistent daemon. For workers that do not share state, weigh an external layer cache against transfer, access and retention costs. Inline cache travels with a published image; a separate registry cache can also retain intermediate results. Verify import and export in the build logs. Ordinary layer cache exports do not transfer mutable cache mounts. Publishing a cache is a registry write requiring its own approved destination.
