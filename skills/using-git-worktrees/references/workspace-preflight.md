# Workspace preflight and evidence

Use with the parent skill and shared contracts. Illustrations are not executed; this reference is not a runner, security boundary, permission grant or cleanup script.

## Observe and classify

Use authorized read-only inspection through a trusted runner. Canonicalize actual paths using platform-appropriate methods, including symlinks, Windows junctions/reparse points, case behavior and existing ancestors; resolve relative Git paths against the actual working directory. Reject/reconcile unintended GIT_DIR, GIT_WORK_TREE, GIT_COMMON_DIR, index or other overrides and unexpected repository/configuration identity. Do not read unrelated credentials, ignored files or private data.

Example inspections; verify version, options, provenance, cwd and permitted effects; use explicit argv, not interpolated shell commands.

| Observation | Example |
| --- | --- |
| Worktree/bare state | `git rev-parse --is-inside-work-tree --is-bare-repository` |
| Root | `git rev-parse --show-toplevel` |
| Git dir | `git rev-parse --path-format=absolute --git-dir` |
| Common dir | `git rev-parse --path-format=absolute --git-common-dir` |
| Commit | `git rev-parse --verify HEAD^{commit}` |
| Branch/detached | `git symbolic-ref --quiet HEAD` |
| Superproject | `git rev-parse --show-superproject-working-tree` |
| Registry | `git worktree list --porcelain -z` |
| Dirty state | `git status --porcelain=v1 -z --untracked-files=all` |
| Branch syntax | `git check-ref-format --branch <branch>` |
| Existing ref | `git show-ref --verify refs/heads/<branch>` |
| Project-local exclusion | `git check-ignore -v -- <relative-target-path>` |

Reject branch shorthand/expansion and option-like input; validate exact output. Use machine-readable/NUL-delimited results where supported. Inspect exits/errors; distinguish expected absence from inspection failure. Use verified equivalent methods if options unsupported. Status alone is not a full fingerprint or proof ignored files are absent.

| Observed state | Decision |
| --- | --- |
| Ordinary checkout | In place only if authorized, safe and sufficient; provision when needed/authorized. |
| Registered linked worktree | Corroborate canonical path, own common directory and registration; reuse if assigned and suitable. |
| Submodule | Inspect its own worktree registry and superproject context; metadata inequality alone insufficient. A submodule may itself have linked worktrees. Empty superproject output alone is not conclusive. Do not switch to superproject or update submodules automatically. |
| Detached HEAD | Record exact commit and registration, preserve authorized detached state; no automatic branch creation. Detached does not prove host management. |
| Bare/unborn HEAD | No ordinary checkout or usable HEAD respectively; proceed only via explicitly supported authorized route with verified base/target. |
| Locked/prunable/missing/conflicting registration | Preserve and reconcile; no automatic force, unlock, repair or prune. |
| Ambiguous identity/foreign task | Stop and reconcile; no takeover. |

## Provisioning route and preflight

Prefer matching approved workspace, then verified authorized suitable native mechanism, then authorized manual Git fallback. Verify native lifecycle and returned identity; tool names or examples do not prove access. Reconcile native failure or host restriction, never bypass denial. If no safe route, BLOCKED, not automatic in-place fallback.

Choose explicit approved preference, then safe approved convention, then neutral task-scoped external/temporary path. Reject unexpected existing targets, aliases to registered workspace roots, destinations that contain a registered workspace, overlaps with other workspaces, pre-existing nested repositories at or within the destination, tracked content, ambiguous exclusion, symlink/junction escape and unauthorized roots. Containment within the intended source checkout root alone is NOT a conflict: a new project-local worktree target may be a strict descendant of that approved source checkout when its canonical target is authorized, absent or explicitly approved empty, appropriately excluded, free of tracked content and conflicting registrations, and outside Git metadata and other nested repositories/workspaces. This narrow exception permits the intended linked checkout, not reuse of an existing nested repository or unrestricted nesting; never extend it to another task's workspace, a target containing any registered root, a path inside any other registered root, or an aliased/escaping target. If source containment or competing ownership cannot be established, stop. For project-local paths verify the chosen directory and applicable descendants, including negations, not another similarly named path. Use check-ignore -q (exit 0 ignored, 1 not ignored, other/error reconcile) for each relevant path and inspect -v output for rule provenance; verbose output or exit 0 from -v alone does not establish exclusion when a negation matches. Assess applicable descendants and future checkout paths against existing rules; if sufficient exclusion cannot be established without changes, choose an authorized external target or BLOCKED. If exclusion is unclear choose an authorized safe external path or request a decision. No automatic .gitignore or local exclusion changes or commits. Creation changes shared Git metadata; this does not authorize arbitrary repository changes.

Pin approved base to an actual local commit object; no substitution of HEAD/default branch or fetch of missing refs. Check exact local ref and tip, name syntax, prefix collisions, registered checked-out branches including locked/prunable entries, branch/base compatibility and path availability. New branch, existing branch and detached mode are distinct authorized choices. A dirty source checkout is not transferred by creating a worktree from a commit; preserve it. If the task depends on uncommitted content, obtain an authorized recoverable artifact or safe approved alternative first. Fingerprint is not recovery data.

Inspect relevant trusted Git configuration, checkout hooks, filters/smudge, filesystem writes and possible network effects. Do not disable required security hooks or alter shared configuration to bypass checks. Require actual host controls when security isolation is mandatory. Recheck identity, permission, path, ref and base immediately before mutation. Check-then-act is not atomic; if required coordination cannot be established, stop.

Illustrative validated argv shapes (not shell interpolation):
- New branch: `git worktree add --no-guess-remote -b <new-branch> -- <absolute-path> <base-commit>`.
- Existing local branch: `git worktree add --no-guess-remote -- <absolute-path> <existing-branch>` (verify exact ref and expected tip).
- Approved detached mode: `git worktree add --detach -- <absolute-path> <base-commit>`.

Use supported equivalents when needed; no force, -B, guessed remotes or unapproved network operations.

## Verify and reconcile

After creation/reuse corroborate actual registration, canonical root, common directory, actual HEAD and branch/detached mode, scoped worktree/index state and lifecycle. A new workspace should match approved base and expected initial state; a resumed workspace must match approved current candidate, not be reset to the base. Confirm original branch, HEAD and relevant staged/unstaged/untracked state preserved. Native mechanisms may use different representations; verify equivalent evidence rather than claim linked Git registration without proof.

If creation fails, times out or is ambiguous, record observed error and outcome separately. Reinspect registry, target path, ref and original state before retry. A directory without registration is not success; a missing path with registration does not authorize deletion. If desired state verified, reuse without repeating. If no effects and authority still valid, retry only after identifying failure and rechecking preconditions. If partial/conflicting effects, preserve and request authorized reconciliation; no blind retry, automatic remove/force/prune/reset/stash/clean or branch deletion. If outcome cannot be determined, UNKNOWN for outcome and BLOCKED for retry.

Worktrees share objects, refs and potentially configuration/hooks; do not constrain filesystem, network, process, credential or cross-worktree access. Require separate verified enforceable host controls. For required security boundaries, report FAIL when evidence demonstrates a violation, UNKNOWN when evidence is insufficient to establish enforcement or violation, and PASS only when evidence verifies all required boundaries for the relevant scope. Both FAIL and UNKNOWN block dependent execution. If security isolation is not required, the security acceptance gate is NOT APPLICABLE; report actual host enforcement separately according to available evidence, without inferring PASS. A security PASS alone does not establish task readiness or grant additional authority.

## Setup, baseline and record

Determine necessary documented setup, trusted command/argv, cwd, dependency/tool/configuration inputs, writes and possible network access. Setup may be NOT APPLICABLE if unnecessary; missing inputs cannot yield PASS. Verify actual required setup. No automatic install/build/download/production contact.

Reuse baseline evidence only with documented applicability. Use focused affected checks and mandatory gates. A pre-existing baseline failure is not caused by future implementation. Distinguish known unrelated failure, setup failure, unexplained failure and unavailable runner. Required failure/unknown blocks readiness; preserve independent authorized work, route material decisions.

Neutral record: task/repository identity; approved root and canonical workspace path; common Git dir and registration; owner/host lifecycle and route; approved base, actual commit, symbolic ref or detached state; relevant staged/unstaged/untracked state and bounded fingerprint or UNKNOWN; allowed paths; original workspace preservation; setup/baseline check identities, commands, environment, actual outcomes and reuse rationale; security requirements/evidence/limits; blockers, authority, recovery reference, cleanup constraints and next action. Redact sensitive data. Existing authorized record or conversation-only handoff with persistence limitation; verify durable write/readback if applicable. Preserve failed attempts; no cleanup, merge, native activation or security enforcement claims without actual evidence.

## Illustrative cases (not executed)

1. Matching task-owned registered linked worktree: reuse. Foreign ownership: reconcile.
2. Submodule metadata differs: inspect own registry and superproject; no automatic linked classification.
3. Host-managed detached worktree at approved candidate: preserve mode and record identity.
4. Native creation denied: no bypass. Required isolation blocks dependent work.
5. An approved excluded destination strictly inside the source checkout with no conflicting registrations, tracked content, pre-existing repository or escaping alias: permit provisioning if all other gates pass. Mere containment is not a collision. Unignored or re-included checkout path, target containing a registered root, overlap with another workspace or symlink alias: refuse target; no ignore edit, commit or overwrite.
6. Checked-out branch, conflicting destination or missing base: preserve state, reconcile or obtain approved alternative.
7. Timeout with existing path: inspect registration/ref/content; reuse verified desired state only, otherwise preserve and reconcile.
8. Creation succeeded, setup needs unauthorized network: workspace provisioned, setup BLOCKED, readiness unproven.
9. Required baseline tests fail: preserve actual results, authorized targeted investigation or blocker, no unrelated full QA.
10. Distinct worktrees with evidence of unrestricted shared credentials/filesystem access that violates required security boundaries: Git separation only, required security isolation FAIL and dependent execution BLOCKED. If enforcement is merely unverified and no violation is established, report UNKNOWN instead; dependent execution remains BLOCKED.
