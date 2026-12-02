# Checkpoint <ID>

- Timestamp (UTC):
- Project / phase / task:
- Branch / candidate commit or durable artifact identity:
- Working state / uncommitted changes:
- Status and last completed step:
- Active slot and stable task owner / attempt ID / effects state (clear, pending, reconciled):
- Verified reconciliation evidence and authorized disposition before releasing ownership:
- Acceptance criteria and outcomes:
- Evidence (command, environment, candidate, exit/result, log location):
- Completed tasks / valid prior evidence:
- Remaining work and dependencies:
- Blockers / failed checks:
- Decisions / assumptions / approval scope:
- Exact next action:
- Storage location and write verification:

Schema v2 requires explicit effects observations and current or explicitly superseded evidence. Do not use the placeholder values as verified state. Preserve and reconcile v1 records; no automatic migration.

Save in authorized durable storage after each small task and phase. If interrupted, compare current Git/workspace state to this record; reconcile discrepancies and resume the next incomplete step. Do not put secrets or personal data in checkpoints. Record unknown outcomes as unknown, never PASS. If durable storage is unavailable, report that limitation and provide a portable handoff rather than claiming persistence.
