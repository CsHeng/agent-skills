# Test Design

Read this when writing new tests.

- Encode invariants statically in types, schemas, and machine-checked contracts before adding runtime assertions.
- Prefer property-based tests, fuzzing, differential or state-machine models, or formal model checking when invariants, concurrency, ordering, or large input spaces carry the risk.
- Use table-driven examples for finite domain rule matrices, and reserve scenario tests for concrete regressions and user-visible workflows.
- Use Arrange-Act-Assert or an equally clear scenario structure, and name tests by behavior, condition, and outcome.
- Use characterization tests to investigate unknown consumer-relevant behavior before refactoring; keep observations separate from required compatibility and retain only checks a consumer or explicit requirement depends on.
- Keep workflows focused on business sequences, and keep UI and E2E tests narrow and user-visible.
