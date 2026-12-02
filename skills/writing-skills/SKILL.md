---
name: writing-skills
description: "Create or revise reusable skill guidance with evaluation-driven development and independent verification before distribution."
---

# Writing skills

Use for an explicit request or approved task to create or revise a reusable skill. Reuse existing applicable guidance when sufficient; project conventions belong in authorized project documentation, not a new general skill. Follow [decision continuity](../development-orchestration/references/routing.md) and preserve approved requirements. Work only in the approved skill location.

## Author and evaluate

1. Establish the goal, trigger, non-goals, supported host, authorized inputs/tools/writes, observable failures and acceptance criteria before changing guidance. Check overlap with existing guidance in scope; do not scan unrelated personal skill folders.
2. Establish a comparable baseline and independent expected decisions. Use [evaluation guidance](references/evaluation.md): structural checks, behavioral checks, and executable checks when applicable; preserve required gates. A candidate cannot validate itself. Obtain independent review; if unavailable report BLOCKED for that gate.
3. Make the smallest useful change. Use directory-matching metadata, concise instructions, observable branch conditions, clear exceptions, limits and a useful example. Read [authoring guidance](references/discovery.md) for discovery, safety, provenance and storage; use [textual flowcharts](references/flowcharts.md) only for complex decisions.
4. Verify the exact candidate and affected dependencies against independent criteria; retain valid evidence, record actual results and limitations, and do not invent host capabilities, test results or native activation. Use [Verification Before Completion](../verification-before-completion/SKILL.md) and [Code Review](../requesting-code-review/SKILL.md) within their approved scope. Follow [recovery](../development-orchestration/references/recovery.md) for uncertain writes and changed candidates.
5. Return the scoped result, residual blockers and next check. No imposed project files or directories, global steering changes, unrelated data access, telemetry, forced activation, or automatic installation. No automatic upstream push, publication, distribution or integration; require separate explicit authorization and verified rights. Preserve applicable notices and provenance.

An approved skill edit is not approval to change the host or user project. Never delete existing skill or project files to manufacture a failing baseline.
