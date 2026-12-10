# Design Review Checks

Evaluate only the supplied design target and brief under the finding rules, causal scope, and verdict in `review-change`. For a whole-design target, defects anywhere in the artifact are in scope; for a diff-scoped target, a blocking candidate is caused or newly activated by that diff.

## Design-Specific Checks

- Scope and ownership: one bounded change surface with a named owner, a sane dependency direction, and durable truth boundaries that stay put; flag material rollout or recovery risk outside the design's ownership.
- Decisions versus means: flag a material unresolved decision, or an omitted main goal, necessary condition, specified technical choice, or inviolable boundary. Local choices an executor can investigate stay with the executor.
- Acceptance and cutover: verify that success is testable and switching prerequisites are limited to those needed for cutover; coexistence, qualification environments, rollback systems, and observation windows cite a concrete protected interest under `references/replacement-and-cutover.md` in `development-standards`.
- Delivery intent: keep delivery intent, existing authority, and actual capability separate; preserve facts material to feasibility or protected boundaries in the design or an accessible owner record, with supplied facts distinct from assumptions.
- Secondary space: verify that authorized best-effort secondary work is recorded at a useful level of detail; flag commitments that would force item-by-item reapproval.
- Architecture and dependency tradeoff: verify that demand, constraints, ownership, and practical evidence support the choice; flag custom standard-library mechanics where a mature community library or framework already owns the capability, or an omitted library/framework capability boundary when the design introduces non-trivial infrastructure (`references/dependency-selection.md` in `development-standards`). Recovery or reconsideration detail appears where a concrete risk or unsettled premise needs it.
