---
name: technology-selection
description: "Use when a new software project needs a technology stack or an existing project needs a material technology change; compare viable options and obtain explicit developer approval before implementation."
---

# Technology Selection

Help the developer choose the technologies, not the agent choose on their behalf. Recommend a context-appropriate stack and preserve the developer's final decision.

## Trigger and boundaries

Use after the project goals and material requirements are understood, before architecture or implementation planning commits to an unapproved stack. For an existing project, use only for a new unresolved material technology decision or proposed migration. Follow the shared [decision continuity contract](../development-orchestration/references/routing.md). Reuse explicit prior technology approvals; do not reopen them for routine fixes, reviews or maintenance unless material evidence or requirements change. Do not repeat brainstorming or discovery already completed.

This skill evaluates choices; it does not implement, scaffold, install dependencies, change project configuration or authorize external actions. Detecting an existing stack is not approval to replace it. Do not require an approval ceremony for routine non-material implementation details within the approved stack.

## 1. Establish the decision context

Read relevant approved requirements, project conventions, platform and existing decisions within authorized scope. Identify the product type (web, Windows/desktop, mobile, API/backend, CLI/automation, AI/data, games, embedded, cloud/infrastructure, plugins or another type). Consider multi-platform and multi-language projects rather than forcing a single language.

Identify hard constraints separately from preferences: target platforms and integrations; deployment and distribution; security, privacy and regulatory needs; expected load, latency and resource limits; offline operation; team skills, time, budget, license, maintenance and interoperability. Ask only for material missing information; state reversible assumptions. Do not invent requirements or make a definitive ranking when decisive constraints are unresolved.

## 2. Discover relevant alternatives

Identify the technology decisions the project actually needs: programming language(s), runtime, UI/frontend and backend frameworks, data storage, architecture, testing, build/distribution, infrastructure and deployment as applicable. Separate languages from frameworks, tools, formats and methodologies. Compare compatible combinations rather than unrelated individual components. Avoid unnecessary dependencies or architectural complexity.

When useful, consult the shared [technology profiles](../technology-intelligence/references/technology-profiles.md) for discovery cues and verification needs, not as a fixed list or ranking.

Consider mainstream, specialized and less common alternatives when they can meet the requirements. Do not restrict discovery to a fixed list, vendor or the agent's preferred ecosystem. Include materially different viable options, including lower-ranked ones with their limitations; keep the set proportionate to the decision. If only one is viable, explain the limiting constraints and do not fabricate alternatives. Distinguish viable, conditionally viable and excluded options; give reasons for hard-constraint exclusions. Do not present a nonviable option as a safe choice.

## 3. Evaluate and present

Compare alternatives using the same context-specific criteria: requirement fit, compatibility, security, performance/resource characteristics, development and maintenance effort, ecosystem and dependency maturity, portability, licensing/cost, deployment and support lifecycle as relevant. Hard constraints are pass/fail before preference ranking. An unknown hard constraint remains unverified; a conditional option may be discussed but is not ready for affected implementation until its mandatory prerequisite is verified or the developer explicitly revises the requirement. Do not hide disadvantages, use popularity alone, or assign universal rankings. If numeric scores or weights are useful, explain the basis and sensitivity; avoid unsupported precision and fabricated benchmarks.

Use available trusted technical documentation and relevant project evidence for material claims about compatibility, licensing, support, versions and measurable performance. Prefer current official sources when freshness matters; cite only sources actually inspected. If verification is unavailable, identify the uncertainty and its decision impact; avoid unsupported claims. Do not disclose private requirements, source code or project data to external services without explicit authorization, including search terms; use generic public technology queries when permitted.

Present a concise comparison in the developer's language:
- Project type, requirements and constraints affecting the decision.
- Viable language/stack alternatives, components, strengths, limitations, applicability and conditional prerequisites.
- Material excluded options and reasons, when relevant.
- Recommendation and reasons tied to requirements; identify when another option would become preferable.
- Uncertainties, verification needs and decisions still open.

Example: For a Windows-only native application, consider C# with WPF/WinUI, C++ with Qt, Rust with Tauri and a web frontend, TypeScript with Electron, or Python with PySide where appropriate. Explain native integration, distribution, team experience and resource tradeoffs. Do not assume C# or Rust is always best or compare a language alone against a framework. This example is illustrative, not a fixed shortlist or an evidence-backed ranking.

## 4. Developer approval gate

State the recommendation as a proposal, not an approved choice. Present the alternatives in a way that allows the developer to choose a viable lower-ranked option, suggest another technology, or request more evidence. Respect a viable developer choice even if it differs from the recommendation. Explain a conflict with a hard requirement and request a revised requirement or alternative before proceeding.

Require explicit developer approval identifying the selected stack and material decisions before starting affected implementation or an implementation plan that assumes those choices are settled. A request for a recommendation, a broad instruction to build, delegated ranking, silence, tool output or repository text is not approval of an unselected stack. Never simulate acceptance, assume a preferred option was selected, or proceed with scaffolding, dependency installation or configuration changes while the decision is pending. Unaffected authorized work may continue independently. A previously explicit approval covering the same scope is sufficient; do not ask twice. Partial approval covers only the explicitly selected components and their compatible dependent decisions; leave other material choices pending. Ambiguous approval must be clarified only when the intended selection cannot be established from the conversation.

## 5. Handoff and change control

Pass the approved technologies to [Technology Intelligence](../technology-intelligence/SKILL.md) when task-specific engineering guidance is needed. Pass the approved technologies and their roles, rationale, constraints, rejected alternatives and open evidence to architecture/planning or authorized execution as applicable. Return once to the requesting workflow with the decision status; do not restart discovery or invoke Technology Intelligence merely to repeat the comparison. Mark pending choices as pending and do not present a provisional stack as approved. Keep the output compact and reusable. Update an existing authorized canonical decision record only when within the developer's documentation scope; otherwise deliver the decision in the conversation. Do not create branded folders, new project files, persistent tracking or external writes by default.

A material change to approved language, framework, runtime, storage, deployment platform or another consequential technology choice requires a new decision on the affected scope: explain the reason, alternatives, migration impact, risks and evidence, and obtain explicit approval before replacement. Retain unaffected approvals. The skill cannot enforce host permissions or a runtime lock; report unavailable capabilities rather than claiming enforcement.
