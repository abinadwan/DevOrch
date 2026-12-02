---
name: test-driven-development
description: "Apply a test-first cycle to executable features, bug fixes and behavior changes."
---

# Test-Driven Development

## Scope and preflight

Use TDD for executable new behavior, bug fixes and behavior-changing refactors. For behavior-preserving refactors establish a passing characterization/regression baseline; do not manufacture a failure for unchanged behavior. Skip TDD for purely non-functional changes (documentation-only or wording edits without executable impact); use applicable verification. Executable configuration changes are not automatically exempt. For disposable exploration or unavailable test environments, record the exception or blocker, authorization where needed, strongest available check and outstanding evidence. Never present an exception or example-only work as a completed cycle.

Follow shared [decision continuity](../development-orchestration/references/routing.md) and [targeted testing](../development-orchestration/references/targeted-testing.md). Reuse approved criteria, stack, tools, task scope and valid evidence. Do not repeat planning or diagnosis. For an unknown cause or unexpected test failure use [systematic-debugging](../systematic-debugging/SKILL.md) as needed; consume its established cause and reproduction. Consult [Technology Intelligence](../technology-intelligence/SKILL.md) only for necessary technology-specific guidance. Use authorized project-native commands and safe isolated synthetic fixtures; inspect command provenance and effects first. Do not install tools, change configuration, run external services, access secrets or write outside authorized scope merely to satisfy TDD.

## RED — establish expected failure

1. Read [writing good tests](writing-good-tests.md). Derive a focused public-contract test and expected outcome independently from requirements, naming the regression it catches. Cover relevant edge and failure cases.
2. Run the test against verified pre-change behavior in the approved environment. Observe failure for the missing behavior or defect, not a setup, compile, dependency or unrelated assertion error. Correct test/setup defects and rerun before claiming RED.
3. If the test passes, investigate: if existing behavior already satisfies the requirement, record evidence and avoid needless production changes; if the test misses the defect, strengthen it from the contract and rerun. Do not deliberately break correct code or weaken expectations to force RED.

Never delete existing code or user changes because a test was written late. Use an authorized isolated baseline or reproducer for existing implementations; record its fidelity and revision. If executable RED cannot be observed, record why and the strongest available check, not claiming a red-green cycle. Keep required gates blocked or obtain explicit scope disposition; do not silently waive them.

## GREEN — smallest authorized change

Implement only the minimal scoped change after valid RED where applicable. Run the same test and assertions against the candidate and inspect actual outcomes and exit status. Do not weaken tests to obtain GREEN; correct an independently established test defect transparently and re-establish relevant RED evidence. If implementation fails, investigate rather than stack speculative fixes.

Run affected regressions and mandatory CI or acceptance gates as applicable; reuse authentic matching evidence including candidate, dependencies, fixtures, tools and environment. Report unrelated or pre-existing failures without silently broadening the task or calling required failures PASS. Do not require a full suite by default; follow concrete impact and project-required checks. Preserve approved scope and user work.

## REFACTOR — optional after GREEN

Improve structure only if useful and authorized; preserve public behavior. Rerun affected checks after changes. Repeat for the next distinct behavior. Ship required regression tests with the implementation within authorized scope; do not add test-only production methods.

Record baseline/candidate, test identity, commands, environment, expected and observed failure/pass, affected or reused checks, exceptions and blockers in the authorized evidence location. No imposed branded files, external disclosure or invented results. Use [verification before completion](../verification-before-completion/SKILL.md) for the separate completion gate; this does not authorize merge, publication or integration. A prepared test, static inspection or simulated response is not observed RED/GREEN or host activation.
