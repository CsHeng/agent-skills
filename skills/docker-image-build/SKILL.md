---
name: docker-image-build
description: "Use for Docker image creation, optimization, validation and publication: Dockerfiles, BuildKit and buildx builders, CI and layer cache reuse, single-platform and multi-architecture builds, and Compose platform selection. Live cross-component failures belong to runtime-diagnosis; container hardening belongs to security-guardrails."
---

# Docker Image Build

Use this method when the outcome is an image, a build decision or evidence about build performance. For authorized Dockerfile or workflow edits, `implement-change` owns the repository change. Route an unexplained failure across deployed services to `runtime-diagnosis` and preventive container controls to `security-guardrails`.

## Choose The Build

- Identify the source revision, build context, Dockerfile, requested targets and delivery destination. Use the project's build entrypoint and declared platforms. A single target needs only that platform.
- For cross-compilation, multiple targets or a Compose platform mismatch, read [Multi-Architecture Builds](references/multi-architecture.md). Use `docker compose` and omit the obsolete top-level `version` field.
- For Dockerfile design, repeated downloads or build-time regressions, read [Dockerfile And Cache](references/dockerfile-and-cache.md). Keep toolchains in build stages and run the final image as a non-root user where practical.
- For builder selection, persistence or reclamation, read [Builder Lifecycle](references/builder-lifecycle.md). Before running `docker buildx`, read [Buildx Commands](references/buildx-commands.md). Keep builder selection, local verification and publication separate.

## Verify And Deliver

Validate the image for each requested platform. Load and start a native image, then check the service's health or a CLI's expected output. Use an available compatible runtime for other targets. Identify any omitted check and why; a successful build or manifest inspection alone establishes no runtime result.

When cache reuse is the goal, compare equivalent builds across the boundary that used to lose state. Report the affected steps and what actually hit, expired or downloaded again.

Publish only with explicit user authorization for the image and tag. Verify the registry digest and requested platforms. If publication rebuilds the image, check that the tested inputs still apply and validate the resulting artifact before claiming it matches the local build. Deployment follows the project's separate delivery workflow.
