# Supplemental skill routing

Load only the needed specialization. Existing task-specific routes remain canonical for planning, debugging, TDD and review. Host capability, scope, evidence and recovery gates take precedence; no automatic external writes or invented Skill tool. Resolve through actual host or read bundled files. See [inventory](../../../docs/APPROVED_SKILLS_INVENTORY.json).

| Skill | Phase | Trigger |
|---|---|---|
| [codebase-design](../../codebase-design/SKILL.md) | Analyze/design | Design a selected module interface or its test boundary. |
| [improve-codebase-architecture](../../improve-codebase-architecture/SKILL.md) | Analyze/design | Identify and rank subsystem refactor candidates before detailed interface design. |
| [domain-modeling](../../domain-modeling/SKILL.md) | Analyze/design | Domain terminology, business rules and distinct consequential decision records. |
| [handoff](../../handoff/SKILL.md) | Any/checkpoint | Compact verified context for another agent or fresh session. |
| [triage](../../triage/SKILL.md) | Analyze | Explicit maintainer request to triage issues or PRs: classify, verify claims and prepare an actionable brief; not implicit invocation for routine implementation or code review. |
| [to-tickets](../../to-tickets/SKILL.md) | Design | Convert an approved plan into dependency-aware implementation tickets. |
| [wayfinder](../../wayfinder/SKILL.md) | Analyze/design | Plan multi-session efforts with unresolved decisions. |
| [prototype](../../prototype/SKILL.md) | Design | Build a disposable prototype to answer a UI, state or logic question. |
| [retro](../../retro/SKILL.md) | Analyze/after completion | Review a completed session for evidence-based workflow improvements. |

Architecture routing: choose candidate discovery or selected-module interface design according to the requested output. Do not run both workflows for the same deliverable. A distinct follow-up may consume existing findings without repeating analysis. Additional unrequested architecture review follows the optional-work choice in [routing](routing.md); explicit requests do not need a second confirmation.
