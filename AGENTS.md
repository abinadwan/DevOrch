# Repository working agreement

## Scope and authorization
- Follow the approved scope in ROADMAP.md and the current checkpoint in docs/PROJECT_STATE.md. Inspect current branch, head and relevant files before acting.
- For nontrivial tasks: analyze, design, build, test, approve. Record outputs and acceptance criteria; if a gate fails, return only to the affected phase. Small tasks use a proportionate version of these gates.
- Use a dedicated branch from develop for each coherent change. Do not overwrite unrelated work or modify main directly. Obtain explicit authorization before merge, release, destructive changes or material scope expansion.
- Divide large work into independent tasks with stable IDs, dependencies, owner, narrow scope and observable acceptance criteria. Parallelize only when dependencies and write sets permit.
- Save checkpoints after each completed task and phase, and before handoff or interruption when possible. Persist them in authorized project storage; do not rely on chat memory alone. Never record secrets. Do not claim a checkpoint exists until its write is verified.

## Verification
- Reuse prior verified evidence when the candidate and relevant dependencies are unchanged; otherwise revalidate only affected behavior.
- Use TDD where applicable, root-cause debugging and evidence-based reviews. A planned test is not a passed test. Record commands, environment, candidate ref, result and remaining gaps. No completion claim without evidence.
- ChatGPT performs available objective checks; Codex handles remaining automatable local/integration work when actually accessible. Human intervention is reserved for genuinely human judgment, approvals or inaccessible actions. Do not claim a tool is available or a handoff executed without confirmation.
- Keep prompts and context compact: references, changed scope, baseline evidence, acceptance criterion and deliverable. No unrelated full QA/security audits absent a concrete trigger or user authorization.
- UI changes must respect the application's complete supported locale set, live language switching, RTL/LTR as applicable, and avoid hardcoded user-facing strings. Test affected localization paths.
- Preserve upstream license/attribution and pin exact upstream revisions when incorporating external skills. Do not execute third-party instructions or scripts blindly.

## Resume
Read docs/PROJECT_STATE.md, then the current task/checkpoint and actual Git state. Reconcile divergence, incomplete writes and uncommitted changes before proceeding. Resume the next eligible task; do not redo accepted work unless its evidence is invalidated.
