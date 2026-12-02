---
name: prototype
description: "Use for requested disposable interactive UI, state or logic experiments; ask before optional experiments. Not static design comparison or production implementation."
---

# Prototype

## Trigger and scope

Activate when the developer explicitly requests a prototype, interactive mockup or runnable logic experiment; literal skill name is not required. Do not ask again for an explicitly requested experiment within scope. If a distinct uncertainty would benefit from an optional experiment, explain the benefit and ask before optional work; skip if declined or unanswered. Do not activate solely for static mockups, ordinary design discussion or clear approved production implementation. Prototype approval is not production approval.

Follow the shared [decision continuity contract](../development-orchestration/references/routing.md). Reuse approved designs, requirements and evidence without repeating discovery or reopening decisions absent material changes. Name the question and success criterion, target interactions or logic, synthetic inputs, constraints and exclusions; ask only material unanswered questions. For logic, create a minimal runnable demo with observable state and edge cases. For UI, compare meaningfully different functional variants only when relevant, under existing conventions.

## Execution boundary

Mark the model disposable and separate from production. Use the least burdensome authorized mode that actually supports the experiment:

1. Prefer a verified host-native interactive prototype when suitable; wire actual state changes, relevant controls and reset behavior rather than static decoration.
2. Use a standalone, self-contained artifact when needed and within the authorized artifact scope. Do not modify production or existing project files. Keep it isolated; no automatic network requests, external scripts or persistent storage.
3. Use an isolated runtime only when necessary, with explicit authorization and verified environment and security prerequisites. A local server requires explicit authorization and all applicable environment, browser isolation, session access and opening gates verified; do not enable or reuse the disabled Brainstorming local companion to bypass these gates. Any dependency installation requires separate approval when needed.

Default to synthetic data and memory-only state. No live credentials, no live API integrations, no real databases, no automatic external writes or publication. Do not transfer private data, request credentials or invent tool access. No unauthorized deployment; external deployment is outside the default prototype scope and requires a separately authorized safe path. Artifact deletion or cleanup affecting files requires approval; no automatic promotion to production. If no authorized runnable mode is available, explain the blocker and offer a clearly labeled static or textual alternative; do not call it a runnable prototype.

## Verify and conclude

Exercise the relevant logic, interactions, state transitions and edge cases using available authorized tools; report actual observed behavior against the success criterion, including failures, unverified items and host limitations. Prefer direct verification; delegate only to capable authorized agents when necessary, and request human input only for judgments or checks the available tools cannot perform. A source check or self-report is not proof of runtime behavior. Do not claim a control works unless observed or explicitly label it unverified. Reuse unaffected verified evidence; retest changed behavior and directly affected regression paths.

Present results and limitations; ask for the developer's decision to accept, refine or reject when not already given. Record the outcome, decision, rationale and artifact reference in the authorized canonical record, without duplicate files or secrets. If recording is unavailable, disclose it. Prototype evidence is not production QA; implement accepted decisions separately only with authorization and the normal test gate.
