# Writing good tests

Read when designing or changing tests, mocks or test helpers.

## Test a meaningful break

Before writing a test identify the observable regression it must catch: wrong branch, missing validation, wrong argument, missing state change or side effect. Derive expected values independently from approved requirements using literals and hand-checked synthetic fixtures. Never compute expected results with the same production function or helper.

Example (illustrative TypeScript assertions, not an instruction to install a framework):

```ts
// Tautology: both sides use the implementation.
expect(normalizeName("  Ali  ")).toBe(normalizeName("  Ali  "));
// Independent contract assertions.
expect(normalizeName("  Ali  ")).toBe("Ali");
expect(normalizeName("   ")).toBe("Anonymous");
```

Avoid change detectors asserting private implementation details, incidental constants or exact wording unless part of the public contract. Test consumer-visible behavior rather than private layout. Test your boundary contract rather than framework mechanics; use a narrow characterization check for a relevant uncertain dependency assumption. Trivial forwarding needs a separate test only when it enforces a contract. Static checks verify structure, not runtime behavior. For agent instructions assess actual consumer behavior against independent fixtures and criteria; source text or the candidate skill's self-report is not proof of behavioral compliance or native activation.

## Real behavior and test doubles

Prefer real components where safe. Before introducing a mock, identify relevant real dependency side effects and preserve those the test relies on. Mock at the external or costly boundary, not the behavior being tested. Use representative mock response shapes and error fixtures matching the documented contract and fields relevant to consumers. Specify expected arguments, counts and ordering only where contractual. Assert real outcomes and meaningful interactions; a mock's existence or programmed return value proves nothing about the system.

Example: test a real report service with a fake network transport; preserve real serialization, validation and state changes. Assert emitted payload and returned report/error using independent fixtures. Do not replace the report service with a mock and assert its canned response.

If double setup dominates or hides relevant behavior, prefer a scoped safe integration test. Keep cleanup and test-only helpers in test utilities, not production classes. Use synthetic credentials and isolated resources; no unauthorized real API calls, destructive cleanup or reads of unrelated files. Do not introduce dependencies or change the approved stack without authorization.

## Asynchronous test reliability

Use deterministic synchronization and a bounded wait with an appropriate timeout or deadline provided by the existing test framework. When waiting for an intermediate event, observe operation rejection and early completion as competing outcomes; fail promptly if the operation settles before the required event. A missing event must produce a useful failure rather than an indefinite wait. Avoid arbitrary sleeps and unhandled asynchronous errors. Use finally or test teardown to release or cancel controlled pending work and clean up isolated resources even when assertions fail. Observe outstanding task results and preserve the original failure; cleanup must not mask it.

## Mutation reasoning and delivery

For each important behavior consider realistic mutations (wrong branch, wrong argument, empty/default return, missing validation or state change). Identify which test catches each relevant mutation; strengthen gaps from the contract. A mental mutation check is reasoning, not an executed mutation test. Run actual mutation tests only when justified by risk or evidence and an appropriate authorized tool/environment is available; do not introduce a tool or run a broad suite merely for this step. Record actual versus inferred results separately.

Ship the needed tests with the authorized implementation. Cover relevant boundary, success and error cases without duplicating tests for coverage alone. Run affected checks and reuse valid evidence under the shared targeted-testing contract.
