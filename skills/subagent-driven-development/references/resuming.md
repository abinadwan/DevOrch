# Resuming

Use the shared recovery protocol and authoritative ledger. Read back candidate, branch, worktree, task ID, owner, dependencies, acceptance decisions and evidence. Reconcile an active task before choosing another. Unknown dispatch, incomplete attempt or ambiguous ownership is not proof of failure or completion; check actual state and avoid duplicate execution. Preserve partial work and evidence; record changed identities and invalidate only affected evidence. Never automatically reset, delete, overwrite or replay an unresolved attempt.

Maintain PLANNED, IN_PROGRESS, BLOCKED, VERIFIED and ACCEPTED as the canonical states; reports do not transition them automatically. Persist and read back authorized transitions; use CAS only if genuinely supported. If the ledger is unavailable, provide a sanitized handoff with exact identities, prior state, evidence references, blockers and next authorized action.
