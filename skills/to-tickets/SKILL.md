---
name: to-tickets
description: "Convert approved plans into traceable, dependency-aware implementation tickets; draft by default, publish only with authorization, never execute by implication."
---

# To tickets

## Activation and boundaries

Use when the developer explicitly requests ticket preparation or an approved plan needs ticket-level tracking within agreed scope. Follow the shared [decision continuity contract](../development-orchestration/references/routing.md) and [recovery protocol](../development-orchestration/references/recovery.md). Reuse approved requirements, decisions, existing IDs and valid evidence. Skip unnecessary ticket conversion for simple work or routine resumption; reuse an existing adequate task ledger or tickets instead of duplicating them. For an unapproved plan provide clearly marked non-actionable drafts only if requested; do not turn unresolved decisions into approved implementation work.

Draft mode is the default for preparation: return ticket specifications without external writes. Publishing or updating tickets requires explicit authorization, verified target and available permission for the particular operation. Do not request repeated approval for an unchanged operation already explicitly authorized. Execution requires separate authorization; ticket readiness, plan approval and publication alone do not grant it. Stop at the requested conversion or verified publishing outcome.

## Ticket contract

Slice vertically into independently demonstrable behaviors with proportionate detail. Use stable IDs linked to the source task and plan revision/candidate; retain existing identifiers or map new child IDs explicitly. Include title, objective, requirement references, priority, dependency IDs and blockers, write scope, out of scope, observable acceptance criteria, planned verification commands/tests and expected results, evidence references, owner or required execution capability, and status. Mark proposed commands, unknown owners and unavailable evidence honestly. Use compact tickets for simple tasks; split complex work only where separate deliverables can be verified. Keep existing decisions and evidence by reference, not by copying the entire plan. Check requirement-to-ticket coverage, interface consistency, and missing or overlapping scope. Preserve valid completed tasks and mandatory security, compatibility, integration and acceptance gates; do not create new execution tickets for already accepted work unless changed evidence requires scoped follow-up.

## Dependencies and readiness

Use recovery status semantics PLANNED / IN_PROGRESS / BLOCKED / VERIFIED / ACCEPTED. Readiness is derived, not a new persisted status: a planned ticket is ready for authorized execution only when its required prerequisites and evidence are satisfied, its scope is clear, blockers are absent, and authority and capabilities are verified. Reject dependency cycles and missing dependencies; distinguish waiting prerequisites from a blocking failure. Identify the ready frontier without starting work. Preserve accepted tasks unless affected evidence becomes invalid; reconcile only affected dependents. Proposed parallel lanes require independent write sets, compatible interfaces, actual execution capabilities and separate authorization; honor the recovery ledger's one-active-task contract or separately coordinated lanes. For wide breaking refactors use expand, migrate in bounded batches, and contract after a required compatibility and integration verification gate; remove legacy behavior only when migration evidence and relevant authorization are established. No completed or verified claims without actual evidence; acceptance requires applicable approval.

## Secure persistence and reconciliation

Verify the exact target repository/project/tracker, current authorization, visibility and supported operations before publishing. No assumed tools, ownership, assignment or permission. Save only to the authorized canonical ledger or tracker; no automatic external disclosure. Minimize data and redact secrets, credentials and private logs. Resolve existing tickets by stable plan/task identity and recorded tracker IDs; reuse matches and avoid duplicate creation. Update only authorized fields, never silently overwrite a newer record. Where supported use actual compare-and-swap or a verified tracker concurrency/idempotency mechanism; do not claim atomicity or duplicate prevention guarantees where absent. If safe mutation is not possible, stop and return a portable sanitized draft with the limitation.

Verify actual readback of destination, ticket ID, intended content and dependencies after each write. For an unknown write result, reconcile actual tracker state before retrying; do not blindly repeat creation. Preserve confirmed IDs and evidence on partial success, identify failed or uncertain items, and resume only outstanding authorized writes after reconciliation. If readback or access is unavailable, disclose unverified state and supply a portable handoff rather than claiming persistence. Do not close parent issues automatically, delete tickets, change assignees, or trigger implementation without separate applicable authorization.

Example: Convert an approved API-and-UI plan into linked tickets, retain the API's existing accepted ticket and evidence, draft only the pending UI ticket with its prerequisite and test criteria, and create it in the verified tracker only if authorized.
