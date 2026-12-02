---
name: wayfinder
description: "Map unresolved decisions for complex multi-session efforts or explicit Wayfinder requests; preserve prior decisions without duplicating execution plans."
---

# Wayfinder

## Activation and scope

Use when the developer explicitly requests Wayfinder or when unresolved consequential decisions require multi-session coordination. Otherwise skip settled execution planning, routine recovery, a single design discussion and simple tasks. Do not duplicate an approved implementation plan. Follow the shared [decision continuity contract](../development-orchestration/references/routing.md); read relevant existing requirements, canonical decisions and verified evidence within authorized scope. Define destination, boundaries and excluded scope. Do not expand scope or reopen approved decisions without material changed requirements or evidence; obtain approval when required.

## Decision map

Maintain a compact map of canonical decisions, open decision tickets, unresolved questions not yet precise enough to ticket and excluded scope. Distinguish decisions from implementation tasks. Classify supporting work as research, prototype, discussion, prerequisite action; a supporting action is not an approval or implementation authorization. Give each actionable entry a stable ID, status, priority, dependency IDs and blockers, evidence reference, resolution criterion and next action. Record alternatives, chosen outcome, rationale, rejected alternatives and reasons as relevant; link existing records instead of copying them. Use Open / Investigating / Ready / Approved / Blocked / Superseded for decision status; Ready means adequate evidence and satisfied prerequisites, not approval. Preserve superseded decisions with links to replacements; do not mark unresolved questions approved. Keep detail proportionate.

Check missing dependencies, dependency cycles, conflicting decisions and evidence validity. Prioritize high-impact unblocked decisions that unlock dependent work, then independent ready decisions according to risk and cost. Select a feasible next decision; gather authorized evidence and refine affected downstream questions only. If blocked, state the cause and resolution criterion; proceed with unrelated ready work only within approved scope. Claims of parallel work require actual concurrency support, independent dependencies and compatible write scopes. Reserve human judgment for genuine material decisions or approvals; resolve minor reversible details within authority and disclose them. Do not force one ticket per session or restart approved work.

## Continuity and authority

Reuse the existing [recovery protocol](../development-orchestration/references/recovery.md) and authorized canonical records; distinguish decision status from execution checkpoint status. On resume, reconcile the actual project/repository identity, branch/candidate when relevant, record revision, evidence and unresolved changes before selecting the next action. Do not assume inaccessible state; invalidate only affected evidence and dependents. Save useful updates only to authorized storage; verify exact readback and use real compare-and-swap where supported by the recovery protocol. Never overwrite a newer record or claim persistence or concurrency protection without evidence. If storage or safe replacement is unavailable, provide a sanitized portable handoff and disclose non-persistence.

Avoid unrelated access, secrets, credentials and private logs in decision records; external disclosure requires explicit authorization. No automatic ticket creation, tracker publication, implementation, commits, merge or deletion. Do not create duplicate files or branded records. A decision approval does not grant new operational permissions.

Stop when required decisions are resolved, remaining boundaries and dependencies are explicit, and requirements are ready for execution planning; if blockers remain, report them and the next authorized action. When sufficiently specified, an approved plan may be converted using [to-tickets](../to-tickets/SKILL.md) only within requested and authorized scope; no automatic dispatch or new workflow. For example, if data storage blocks synchronization but hosting is independent, preserve accepted authentication, resolve the storage decision first, and investigate hosting independently only if authorized.
