---
name: testing-strategy
description: "Use when writing, changing, or reviewing tests, fixtures, assertions, expected results, or verification logic; verifying applied changes against desired state; designing coverage and execution lanes; or auditing suites. Guides independent, specification-derived checks within the owning workflow. Run unchanged checks directly."
---

# Testing Strategy

## Purpose

Derive the smallest sufficient checks from the user's intended outcome and actual consumer requirements. Use this method for routine test edits as well as strategy design and suite audits. When supporting a workflow, contribute the testing decisions it needs; the workflow retains ownership of edits, reviews, and delivery.

Read [Test Design](references/test-design.md) when writing, revising, or assessing tests, fixtures, expected results, or desired-state checks. Run established checks directly when execution alone is requested.

Read `references/oracle-selection.md` in `skills-routing` when the outcome is settled and the executable oracle method still needs a decision. For multi-client API contract ownership and layer decomposition, use `api-contract-strategy`.

Size verification by the protected boundary and its failure modes; add a coverage threshold gate under the conditions in the Coverage section of `references/ci-config.md` (non-coverage quality gates follow `development-standards`).

## What The Check Must Prove

Express the requirement as an observable invariant, relationship, or state transition before choosing a test technique. Identify the preconditions, what may vary, and the failure the check must detect. Confirm the fixture actually reaches that case.

Derive the expected result independently of the implementation under test. Treat mutable desired state as input: verify its projection and observable effects against the authoritative declaration, and assess the declaration itself against independent policy. Current values or output alone do not establish a requirement.

Judge the assertion in both directions: would a legitimate variation still pass, and would a plausible violation fail even if counts, formatting, or other incidental details stayed the same? Use the answers to refine the check.

## Strategy Mapping

When selecting or auditing a strategy, use the relationships below to identify the decisions that matter, and explain the relevant choices in the owning deliverable:

```text
boundary -> oracle -> fixture/environment -> owning suite -> CI/release lane -> diagnosis owner
```

1. Name the user outcome or consumer behavior being protected and its owner.
2. Carry forward the selected executable oracle and record the failure class it detects.
3. Choose the smallest realistic fixture and environment.
4. Place the check in the suite that owns diagnosis.
5. Assign fast, merge, release, or runtime execution.
6. Define what a failure means and who repairs it.

Use the lowest existing boundary that observes the failure; add a verification layer when a required invariant needs a higher observable boundary.

Prefer formal and specification-derived verification over ad-hoc example lists whenever the boundary supports it: encode invariants statically first through types, schemas, and machine-checked contracts; use property-based testing, fuzzing, differential or state-machine models, or formal specification and model checking (such as TLA+ or SMT solvers) when concurrency, ordering, authorization, state transitions, or large input spaces carry the risk; and reserve concrete example and scenario checks for specific domain rules, regression anchors, and cross-boundary user journeys.

When a boundary needs UI, device, browser, or system-level automation machinery, read [Automation Sourcing And Driver Evaluation](references/automation-sourcing.md) before writing driving code: compose existing tools by layer, starting from the selected framework's own testing guidance, and own only scenarios, fixtures, and domain probes.

Keep a few risk-representative cross-boundary scenarios for interactions observable across components; use focused static, property, unit, or integration checks for detailed logic and diagnosis. User-experience goals need corresponding scenarios, such as independent selection across business groups or a first-run initialization source; parser, existence, or golden checks cover other properties.

## Classification

When classifying or auditing existing checks, read [Test Layering And Suite Audit](references/test-layering-and-suite-audit.md) for classification coordinates, evidence classes, the smallest-sufficient-layer rule, suite cohesion, dispositions, and the audit procedure.

Choose the primary evidence class from the highest real boundary the check exercises, and treat evidence class and execution lane as separate decisions. Add higher-boundary evidence when the protected behavior depends on real serialization, persistence, provider interaction, a multi-operation workflow, UI behavior, or deployed conditions.

For API systems, verify schema compatibility and semantic compatibility as separate properties: structural diffing proves wire shape, while dedicated contract or behavioral checks prove units, retry behavior, consistency, migration semantics, and status meaning.

## Red-Green Verification

- For behavior changes and bug fixes, identify the failing consumer outcome and an independent expected result, then write or identify a failing test or narrow reproducer before implementation when a correct seam exists. Add a persistent regression test when requested, required by repository policy, or needed to catch a failure existing checks miss.
- Confirm the oracle fails for the expected reason and distinguish typos or environment errors.
- Implement the smallest change that makes the reproducer pass.
- Rerun the affected oracle after the repair and retain results that still cover unchanged behavior, inputs, and conditions.
- For configuration changes, match the check to the claim: parser or schema for structure, actual consumer for behavior, authorized readback for applied state.
- For docs-only, generated, or exploratory changes, record the fitting lint, build, generation check, or manual evidence.
- When the user asks for TDD, test-first work, red-green-refactor, or vertical slices, read [TDD Vertical Slices](references/tdd-vertical-slices.md).

The main agent owns one verification strategy for the whole change; apply `development-standards` (Verification And Review) for timing, worker results, failure classification, and sufficiency.

## Documentation And Markdown Verification

When the change or audit touches Markdown, prompt or instruction files, or generated documentation, read [Documentation Verification](references/documentation-verification.md). Verify documentation through its real consumer: linter, link or build check, executable example, or schema check of a machine-read field.

When efficacy measurement is requested or a bounded risk judgment justifies it, use [Agent Skill Evaluation](references/agent-skill-evaluation.md) with the necessary execution authority and budget. For offline review of goal, risk, and discretion behavior, read [Goal And Risk Cases](references/goal-and-risk-cases.md).

## State, Recovery, And Proportionate Safeguards

When evidence for change-sensitive state is unresolved (retained-state migration, backup/restore behavior, rebuild-versus-replace for authorized disposable state, reuse of earlier evidence), read `references/oracle-selection.md` in `skills-routing`.

Tie each new hash, restore proof, replay mechanism, deployment rehearsal, or test gate to the affected behavior and a concrete failure mode, and use existing project evidence when sufficient (`development-standards`, Evidence Without Extra Machinery). Keep checksums, signatures, or exact bytes where a real artifact, protocol, cryptographic operation, or explicit user requirement depends on them.

Review the suite and instructions the bounded change touches.

## Oracle Integrity

- Protect the underlying requirement. Within authorized edits, remove or replace tests and agent-added guards that have no requirement or consumer basis, including incidental library behavior and arbitrary source or fixture bytes; establish that basis from actual requirements and consumers. Exact wire bytes, cryptographic vectors, and explicitly required output remain valid oracles where they carry the contract. Revise an earlier model-declared test plan when the required outcome stays protected.
- Keep an oracle that protects a real requirement and make the implementation satisfy it (`implement-change`, Goals And Discretion); removing a self-imposed constraint while preserving required behavior is a correction.
- Name the oracle type (example, scenario, contract, property, model, current-behavior snapshot, meta-oracle, or runtime oracle) when it clarifies what a check proves or who repairs a failure.
- Judge test additions and removals by the protection gained or lost and their maintenance cost.
- Use readiness probes for deterministic execution. Assert exact values, order, or representation when the contract fixes them; otherwise assert the required relationship precisely.
- Preserve exact negative and boundary behavior where it carries domain meaning.

## Fixtures And Environments

- Use deterministic fixtures with explicit setup and cleanup, and keep each test independent without shared mutable state.
- Reuse a fixture, expected output, or small helper when cases share the same meaning; keep case-specific semantics separate.
- Exercise the real owned boundary; mock only dependencies outside it.
- For ordinary trusted repository checks, reuse the project's working toolchain and test environment, and isolate or override databases, ports, caches, temporary files, and environment variables where concurrency, contamination, determinism, or protected-state exposure requires it.
- When untrusted execution, credential exposure, an environment-sensitive contract, or a hermetic-test policy applies, use a clean environment with an explicit allowlist (see Subprocess Environment Isolation in the layering reference and Deterministic Environment in `references/ci-config.md`).
- Keep unauthorized credentials and protected services out of test reach, and redact sensitive failure output.
- Use live credentials, production state, or hardware only when the user request or an approved plan covers them; default to local fixtures.

## CI And Release Placement

When assigning lanes, read [Capability-Based CI](references/ci-config.md).

## Output Contract

When this skill owns the response, lead with the recommended testing decision and its basis. Include the protected behavior, oracle, placement, environment, commands, ownership, failure modes, and coordination where they affect that decision. Choose prose, a list, table, or diagram for clarity.

For an audit, state the scope actually examined and give supported recommendations to keep, refactor, replace, delete, split, or move checks to another lane. A requested complete audit accounts for every entry point in that scope; a focused assessment reports representative findings and their limits.

## References

- [Test Layering And Suite Audit](references/test-layering-and-suite-audit.md)
- [Automation Sourcing And Driver Evaluation](references/automation-sourcing.md)
- [Documentation Verification](references/documentation-verification.md)
- [Test Design](references/test-design.md)
- [Python Testing Examples](references/examples-python.md)
- [Go Testing Examples](references/examples-go.md)
- [Capability-Based CI](references/ci-config.md)
- [TDD Vertical Slices](references/tdd-vertical-slices.md)
- [Agent Skill Evaluation](references/agent-skill-evaluation.md)
- [Goal And Risk Cases](references/goal-and-risk-cases.md)
