# Test Design

Use this when writing, changing, or reviewing a check, including an expected result in an existing suite.

## Choose The Source Of Truth

- **Policy:** Exercise the rule with small synthetic inputs. Derive the allowed and denied outcomes from the requirement, including when a declaration itself violates policy.
- **Projection:** Read mutable selections from their authoritative source. Compare the actual consumer input or rendered output by stable identity, checking required membership, uniqueness, and per-identity relationships. Derive expectations independently of the transformation being tested.
- **Convergence:** For an authorized apply, compare the relevant observed state with the intended change and check that protected objects retain their prior state. Check repeat application when idempotence matters and the operation is authorized. Keep render evidence distinct from live readback.
- **Compatibility:** Construct historical states independently of current defaults. Evaluate admission against the trusted baseline when the candidate has no authority to change the rule. Check historical data retention separately from what the current system accepts.

When an expectation breaks, determine whether the requirement changed, the implementation regressed, or the fixture drifted. Replace a copied release, count, or setting with the relationship it was meant to protect instead of updating the literal to match today's configuration. Keep exact protocol constants, explicit safety limits, and independently derived answers for fixed examples.

## Challenge The Assertion

Reason about a legal variation and a meaningful violation. Use a focused mutation or counterexample when the distinction is uncertain.

| Claim | Variation to accept | Violation to catch |
| --- | --- | --- |
| Each node receives its declared address and priority | Change a valid priority and project it faithfully | Swap two addresses while preserving the address set |
| Every published namespace meets the access policy | Change the number of approved namespaces | Omit one required binding while duplicating another |
| Patch upgrades follow the patch policy | Move the baseline and construct a new patch from it | A fixed target now changes only the digest, so the fixture no longer exercises a patch |
| A service is ready only when both listeners work | Reverse independent probe order | Either listener fails while the other succeeds |

Check that the inputs establish the named scenario before interpreting its outcome. For a patch case, establish the version relationship independently of the classifier under test. For a denial, distinguish rejection by the intended rule from an earlier setup failure.

## Exercise The Consumer

Use a structured parser for field relationships, a real consumer for execution semantics, and an authorized observation for deployed behavior. For example, evaluate a shipped query with the relevant engine and controlled data. A source substring or a schema check cannot establish the query result.

Keep different decisions separate: a valid configuration may render successfully and still require manual approval. Exercise both decisions at their owning boundaries.

## Choose A Test Form

- Encode invariants statically in types, schemas, and machine-checked contracts before adding runtime assertions.
- Consider exhaustive enumeration for small state spaces. Prefer property-based tests, fuzzing, differential or state-machine models, or formal model checking when invariants, concurrency, ordering, or large input spaces carry the risk.
- Use table-driven examples for finite domain rule matrices, and reserve scenario tests for concrete regressions and user-visible workflows.
- Use Arrange-Act-Assert or an equally clear scenario structure, and name tests by behavior, condition, and outcome.
- Use characterization tests to investigate unknown consumer-relevant behavior before refactoring; keep observations separate from required compatibility and retain only checks a consumer or explicit requirement depends on.
- Keep workflows focused on business sequences, and keep UI and E2E tests narrow and user-visible.
