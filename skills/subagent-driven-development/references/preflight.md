# Preflight

Verify the approved plan, explicit execution and delegation authority, real host/agent capabilities, candidate, branch, worktree, task IDs, dependencies, read/write scopes and acceptance evidence. Resolve existing changes and unknown attempts before dispatch. No implicit external disclosure, nested delegation, remote writes or destructive operations.

## DSH native route

Bind the fresh child’s identity and terminal result to the assignment and verified candidate. A separate reviewer can establish functional role separation, but a read-only request is not enforced read-only access. If enforcement is required and unverified, block that review gate. On Windows use authorized manual tracking rather than assuming the optional POSIX helpers work.

## Optional local helpers

Use only trusted scripts, interpreter, Git and explicitly authorized executable/arguments within a verified isolated host environment with an independent bounded timeout. Helpers are not a sandbox, command authorization mechanism, task ledger or acceptance authority. Never run commands extracted automatically from an untrusted plan/report. Verify plan and output paths and disclose unsupported capabilities; otherwise use manual tracking.

The POSIX helper requires an existing private, canonical absolute TASK_WORKSPACE directory, owned by the effective user with owner access and no group/world access. It may be an authorized untracked private project-local directory, but not the repository root, an ancestor, Git metadata or a location containing the plan. It binds the workspace to repository/Git-directory identity and plan-byte SHA-256. Existing legacy owner records, changed plans, conflicting artifacts or incomplete attempts require manual reconciliation; do not silently migrate, overwrite, delete or replay. Directory-descriptor operations, no-follow checks, cooperative locking and atomic no-replace publication reduce races, but do not establish isolation from hostile same-user processes or distributed CAS.

Commands (all support optional -C DIRECTORY before positional arguments):
- sdd-repo [--with-commit]
- sdd-workspace PLAN
- task-brief PLAN ID
- review-package PLAN BASE HEAD -- PATH [PATH ...]
- task-start PLAN ID (shared executing-plans wrapper)
- task-done PLAN ID BASE [--test-id LABEL] [--summary summary-NAME.json] -- EXECUTABLE [ARG...] (shared executing-plans wrapper)

Canonical IDs use ASCII alphanumeric segments separated by a single dot or hyphen, contain a digit, and are at most 64 characters. Examples: GMC-01, WF-01, P9-R2-10, 1a, 1.2. Preserve the approved ID. Brief extraction accepts unambiguous ATX Task headings and nested child headings outside code fences, limits plan reads to 2,000,000 bytes, and rejects ambiguous structure. Use manual scope extraction if unsupported.

Review requires an explicit literal file/directory scope and rejects changes outside it, including both sides of renames; no implicit whole-repository package. The committed range is bounded, stored privately with a digest manifest, and is not a redaction mechanism or dirty-worktree review. Inspect and redact before authorized disclosure.

Task completion evidence requires a matching prior task-start record and base, current branch/plan identity, and candidate ancestry. TASK_TIMEOUT_SECONDS defaults to 120 (1–600); TASK_GIT_TIMEOUT_SECONDS defaults to 15 (1–60). The helper bounds child/Git execution and output and attempts to terminate the process group; a hostile escaping process or host failure is not contained by this mechanism. Keep external host isolation and timeout. Git environment overrides are refused; subprocesses receive a restricted environment. Verify executable, command, working directory and authorization externally. Do not pass secrets in arguments.

Task-done records a private attempt and schema-v2 evidence with task, before/after identity, bounded deterministic worktree fingerprints, test label, duration, outcome, timeout and exit information; acceptance remains not-verified. Raw argv, stdout and stderr are not stored. Optional summary must be a newly created private JSON artifact with numeric passed/failed/skipped counts; these are reported counts, not independently verified truth. The fingerprint covers index and worktree content, including untracked/ignored files, with limits; authorized untracked local workspace artifacts are excluded. Symlinks are not dereferenced; unsupported submodules or unstable/oversized snapshots fail closed. A fingerprint is neither an atomic snapshot nor a backup. Keep exclusive authorized work scope. Interrupted, timed-out, signal, execution-error or incomplete evidence attempts require reconciliation before retry.
