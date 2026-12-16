# Multi-Architecture Builds

Choose platforms from the consumers. A cross-build may have one target; multiple targets require an output that preserves the full platform set.

## Keep Build And Target Platforms Distinct

Use a native worker for the toolchain. In a cross-compiling stage, pin the compiler base to `$BUILDPLATFORM` and redeclare the automatic target arguments inside the stage that reads them. Leave the runtime stage on the requested target. Confirm that each base image and downloaded native artifact supports that platform and variant.

For a pure Go binary that supports static linking, the relevant stages can look like this:

```dockerfile
ARG GO_BASE
FROM --platform=$BUILDPLATFORM ${GO_BASE} AS build
WORKDIR /src
COPY . .
ARG TARGETOS
ARG TARGETARCH
RUN CGO_ENABLED=0 GOOS=$TARGETOS GOARCH=$TARGETARCH go build -o /out/app ./cmd/app

FROM scratch
COPY --from=build /out/app /app
USER 10001:10001
ENTRYPOINT ["/app"]
```

Supply the approved compiler image as `GO_BASE`. Use a runtime base with the libraries, trust roots and data the binary needs. For cgo or native extensions, use a target toolchain and matching sysroot or a native target worker. Map `TARGETVARIANT` when the compiler or binary distribution distinguishes variants.

## Verify The Output

- Prefer native workers or cross-compilation. Use emulation only when the target requires it and no lighter method answers the question.
- With Compose, inspect the rendered service `platform`, build `platforms` and resolved image. Match the service platform to an available manifest and include it among explicit build targets.
- Load a single native target for a local smoke test. For a multi-platform artifact use an OCI layout or an authorized registry. Check each requested OS, architecture and relevant variant in the result, then run the matching image on an available target runtime. Report compilation, manifest coverage and startup evidence separately.
