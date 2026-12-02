---
name: brainstorming
description: "Use for explicit ideation or material unresolved design decisions; skip clear approved implementation and routine fixes without design choices."
---

# Brainstorming

Read relevant project requirements, canonical decision records, prior evidence and affected code first. Follow the shared [decision continuity contract](../development-orchestration/references/routing.md). Run for explicit ideation or material unresolved design choices; ask before optional design work outside scope. Skip clear approved implementation, routine fixes and small changes with no design decision.

Ask only material unanswered questions; explain meaningful options, tradeoffs and a recommendation. Resolve technical details within authorized scope; do not reopen approved decisions unless material evidence or requirements change. Clarify purpose, constraints, interfaces and acceptance criteria as needed.

Recommend the context-appropriate solution using applicable best practices and explain why. Do not manufacture alternatives. Compare alternatives when materially different; invite the developer to request more options or propose their own. Assess their proposals objectively. The developer owns material design approval; do not implement unapproved design changes. An authorized disposable prototype using synthetic data can answer a distinct design question, not certify production.

Update the existing authorized canonical record with material decisions, rationale, rejected alternatives and reasons, constraints, pending decisions and supersession. Avoid redundant files and branded directories; if no suitable record exists, use a neutral record only within authorized documentation scope.

For complex or high-impact designs, use [builder check](builder-check-prompt.md) with an available authorized independent reviewer only when it adds value. Otherwise perform a scoped self-review and disclose unavailable delegation when relevant. Do not restart brainstorming or duplicate review.

## Visual design

Offer visual comparisons only when useful. Follow [visual companion](visual-companion.md): use verified host-native preview first; otherwise present a meaningful text comparison by default. The local companion is an optional secondary path only with explicit developer authorization and all applicable environment, browser isolation, session access and opening-mechanism acceptance gates verified. If any gate is unknown, blocked or unsupported, do not launch the local companion or disclose a local URL. Opening a separate view requires deliberate developer action. No production changes before approval.

## Handoff

End design work at approval. Pass approved requirements, decisions, constraints, acceptance criteria and evidence to writing-plans only if a multi-step plan is necessary; otherwise route directly to authorized execution. Reuse records; do not repeat discovery or planning. Preserve required verification gates.
