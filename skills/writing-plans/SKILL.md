---
name: writing-plans
description: "Create proportionate implementation plans for agreed multi-step work or explicit planning requests; reuse approved plans and avoid redundant planning for simple tasks."
---

# Writing plans

## Scope and depth

Follow the shared [decision continuity contract](../development-orchestration/references/routing.md). Use approved requirements, existing project conventions and verified evidence. Activate when the developer explicitly requests a plan or agreed work needs multi-step coordination. For a simple task with clear scope, skip a separate plan unless requested. Use a focused plan for moderately complex work and a detailed plan for high-risk, cross-component or dependency-heavy work. Consider complexity, reversibility and risk, not a fixed task count. Reuse an existing approved plan; update only affected sections when requirements or evidence materially change. Resolve material open decisions before execution; identify unresolved blockers rather than inventing requirements.

Inspect affected code, interfaces, dependencies and tests only within authorized project scope. Avoid unrelated data access, secrets and credentials; no external disclosure of project content without explicit authorization. Do not invent access or capabilities. Planning does not grant execution authority; plan approval does not authorize merge, publication, deletion or other separately controlled actions. Commit only when authorized.

## Task boundaries and dependencies

Include goal, architecture, relevant stack, source design, global constraints and review focus (important failure modes requiring coverage). Split work at independently verifiable boundaries; combine setup and documentation with the deliverable that needs them. Avoid excessive fragmentation. Give each task a stable ID and heading such as "### Task 1: Add validation" (retain literal Task if using the extraction helper). Specify prerequisite task IDs, files/components and write scope, consumed/produced interfaces and exact signatures as applicable, observable acceptance criteria, verification, responsible execution capability and checkpoint. Checkboxes are optional.

Check for missing prerequisites, dependency cycles, interface mismatches and conflicting writes. Parallelize only independent tasks with disjoint write scopes and verified capabilities; serialize or explicitly coordinate overlapping changes. Identify independent ready tasks that may proceed despite unrelated blockers within approved scope. Use actual dependencies, not a rigid order or invented agents.

## Evidence-based verification

For executable behavior specify the failing test assertions, command and expected failure, minimal implementation, passing verification and directly affected regressions. Include relevant security checks and all affected supported languages for localization changes. Map criteria to observable evidence; assign checks to the least burdensome capable authorized party: primary agent first, available authorized helper for remaining automatable checks, developer only for human judgment or checks unavailable to agents. State commands, environment and expected outcomes; never present planned tests as executed.

Reuse still-valid verified evidence with its candidate/environment and rationale for continued applicability. Retest changed behavior and affected regression paths; expand only with concrete impact evidence or explicit request. Never waive required security, integration, acceptance or release gates. Mark unverified checks as pending or blocked, with reason and next action; do not mark PASS without observed evidence. Describe decisions and exact values rather than entire code bodies unless necessary.

## Approval, persistence and recovery

Check coverage, interface consistency, dependencies, failure modes, write scope, evidence validity and unnecessary detail. Resolve minor reversible details within scope and disclose choices; ask for approval of material unresolved decisions and the plan when required. Do not repeat approval of unchanged approved work. Reuse the approved execution method; select inline or delegated execution only according to actual capabilities, dependencies, risk and cost. If the request is planning only, stop at the plan; do not execute it.

Save a plan only when useful and authorized, in the authorized canonical project record or a neutral Markdown path such as docs/planning/<feature>.md. Avoid duplicate records, branded folders, headers and skill credits. Keep plan lifecycle Draft / Approved / In Progress / Verification / Completed and task states Pending / In Progress / Blocked / Completed when tracking ongoing work is useful; completion requires applicable acceptance evidence, not merely a written plan. Record stable IDs, approved decisions, branch/commit when available, verified tests and open blockers. Reconcile the actual repository state and evidence before resuming from the last verified checkpoint; carry forward valid completed tasks and identify the next ready task. Do not rewrite the plan or restart completed work without material cause. Verify authorized persistence and disclose unavailable storage.

Example: For an approved validation fix with a dependent UI change, plan the shared validation contract first, then the UI using that contract; test the changed validation and affected UI behavior, reuse unrelated verified tests, and keep any unavailable integration check blocked until verified.
