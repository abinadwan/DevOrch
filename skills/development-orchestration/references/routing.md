# Skill routing

Resolve applicable skills by exact reviewed bundled identity using actual host discovery or a local file read. Do not load external versions or excluded skills automatically. Load only relevant guidance and report unavailable capabilities.

## Decision continuity

Applies to every skill: before asking, proposing, planning or executing, read relevant existing project requirements, canonical decision records and prior verified evidence. Reuse approved decisions; reopen only on material changed requirements or evidence. Update the authorized canonical record with material decisions, rationale, rejected alternatives and reasons, constraints, pending decisions and supersession. Avoid duplicate files, plugin-branded directories, secrets and unnecessary raw conversation. If no suitable record exists, create neutral documentation only within authorized scope or ask permission. Verify persistence; disclose unavailable storage.

## Optional additional work

Perform explicitly requested or necessary task-scoped work without a redundant confirmation. When evidence of a material architectural change suggests an additional review outside the requested scope, offer a native choice prompt when actually supported by the host; otherwise ask in the conversation. Offer affected areas only, comprehensive review, or skip. If the developer explicitly requests the review, proceed within that scope. Do not start optional work without a selection, block unrelated approved work, or assume consent from silence. Do not ask again for the same scope unless material new evidence changes it. Never make required verification optional; explain a blocker if a required check cannot run. Apply this principle to other optional skill workflows only when a concrete benefit exists; no routine prompts or automatic full audits.

| Core skill | Phase | Trigger |
|---|---|---|
| [skill-discovery](../../skill-discovery/SKILL.md) | any | Discover applicable skills once; prefer pinned provenance. |
| [brainstorming](../../brainstorming/SKILL.md) | analyze/design | Explicit ideation or material unresolved product/design choices; defer stack comparison and approval to Technology Selection; ask before optional scope expansion; skip unchanged approved designs and routine fixes. |
| [technology-selection](../../technology-selection/SKILL.md) | analyze/design | Unresolved material technology choice for a new or existing project; after requirements, compare viable options and require explicit approval before affected planning or implementation. |
| [technology-intelligence](../../technology-intelligence/SKILL.md) | analyze/design/build/test | Task-specific evidence and guidance for an approved or observed stack; preserve decisions and route only unresolved material technology choices to Technology Selection. |
| [systematic-debugging](../../systematic-debugging/SKILL.md) | analyze/test | Unexpected behavior, failing test or unknown root cause. |
| [writing-plans](../../writing-plans/SKILL.md) | design | Explicit planning requests or agreed work needing multi-step coordination; use approved requirements and evidence, reuse approved plans, and skip separate plans for clear simple tasks unless requested. |
| [using-git-worktrees](../../using-git-worktrees/SKILL.md) | build | Isolation when supported and needed. |
| [test-driven-development](../../test-driven-development/SKILL.md) | build | Feature or bug fix with executable test boundary. |
| [executing-plans](../../executing-plans/SKILL.md) | build | Sequential approved tasks. |
| [subagent-driven-development](../../subagent-driven-development/SKILL.md) | build | Independent delegated tasks with real agent access. |
| [dispatching-parallel-agents](../../dispatching-parallel-agents/SKILL.md) | build/test | Independent write sets or investigations. |
| [requesting-code-review](../../requesting-code-review/SKILL.md) | test | Targeted review before acceptance. |
| [receiving-code-review](../../receiving-code-review/SKILL.md) | test | Validate review claims against evidence. |
| [verification-before-completion](../../verification-before-completion/SKILL.md) | test/approve | Verify candidate and scope before success claims. |
| [finishing-a-development-branch](../../finishing-a-development-branch/SKILL.md) | analyze/design/approve | Version assessment, release planning, authorized branch integration, release execution or hotfix management; no unauthorized writes. |
| [writing-skills](../../writing-skills/SKILL.md) | design/build/test | Author or revise skill; behavioral test gate remains required. |

Technology routing: for new projects, establish goals and material requirements first, then use Technology Selection for unresolved material stack choices before dependent architecture/planning or implementation. After explicit approval, use Technology Intelligence only when task-specific guidance is needed. For existing projects, use Technology Intelligence directly when technology-specific evidence or guidance is needed; route only an unresolved material change to Technology Selection. Preserve prior approvals, keep unapproved choices pending, and continue authorized unaffected work. Do not reopen settled choices, repeat unchanged pending decisions, or invoke either skill for unrelated routine work. Brainstorming owns requirements and non-stack design choices; defer material stack comparisons and approval to Technology Selection instead of repeating that decision in both skills. Return the decision or evidence to the requesting workflow once; do not restart discovery or re-invoke completed guidance for the same task and unchanged evidence. An evidence gap or observed/approved mismatch alone does not authorize a technology change. Neither skill grants execution permissions.

These are routing instructions, not a tool registry or automatic dispatch. Never assert access until the actual host exposes the capability. Applicable namespace, bundled-content and privacy checks remain release gates; host-specific runtime checks apply to the capability invoked or claimed.

For specialized engineering and handoff work, consult [supplemental routing](approved-skill-routing.md). Nine adapted skills extend the 14 retained upstream routes. Prefer retained task-specific guidance for overlapping TDD, debugging and review.
