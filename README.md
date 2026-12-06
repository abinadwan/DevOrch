# DevOrch

<p align="center"><img src="assets/banner.png" alt="DevOrch — Software Engineering Orchestrator" width="100%" /></p>
<p align="center"><img src="assets/logo.png" alt="DevOrch mascot" width="128" /></p>

<p align="center">
  <a href="ROADMAP.md"><img src="https://img.shields.io/badge/Target%20version-v0.2.0-00A6FF?style=flat-square" alt="Target version v0.2.0" /></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Status-Alpha%20candidate-EAB308?style=flat-square" alt="Status Alpha candidate" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22C55E?style=flat-square" alt="License MIT" /></a>
  <img src="https://img.shields.io/badge/Skills-26-6366F1?style=flat-square" alt="Skills 26" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&amp;logo=javascript&amp;logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&amp;logo=nodedotjs&amp;logoColor=white" alt="Node.js" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Markdown-000000?style=flat-square&amp;logo=markdown&amp;logoColor=white" alt="Markdown" />
  <img src="https://img.shields.io/badge/JSON-555555?style=flat-square&amp;logo=json&amp;logoColor=white" alt="JSON" />
  <img src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&amp;logo=gnubash&amp;logoColor=white" alt="Bash" />
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=flat-square&amp;logo=html5&amp;logoColor=white" alt="HTML5" />
  <img src="https://img.shields.io/badge/YAML-CB171E?style=flat-square&amp;logo=yaml&amp;logoColor=white" alt="YAML" />
  <img src="https://img.shields.io/badge/Mermaid-FF3670?style=flat-square&amp;logo=mermaid&amp;logoColor=white" alt="Mermaid" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/ChatGPT-target-10A37F?style=flat-square" alt="ChatGPT target platform" />
  <img src="https://img.shields.io/badge/Codex-target-412991?style=flat-square" alt="Codex target platform" />
  <img src="https://img.shields.io/badge/Claude-install%20%26%20update%20tested-D97757?style=flat-square" alt="Claude installation and update tested by maintainer" />
  <img src="https://img.shields.io/badge/DSH-in%20development-EAB308?style=flat-square" alt="DSH integration in development" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=white" alt="GitHub" />
</p>

**AI-assisted software engineering orchestration for ChatGPT and Codex, with maintainer-tested skill import and update in Claude.**

DevOrch is a portable collection of 26 modular engineering skills for requirements analysis, architecture, planning, implementation, testing, debugging, code review, verification and continuity. It helps developers coordinate software work without repeating approved decisions or valid checks.

**Current source:** `0.2.0` ([stable release v0.2.0](https://github.com/abinadwan/DevOrch/releases/tag/v0.2.0); public repository) | **License:** [MIT](LICENSE)

> The stable v0.1.0 was the initial public skill-pack release, not a certification of host platforms or production environments. All 26 per-skill review dispositions were completed within qualified scopes. Source verification, package integrity, actual host behavior and distribution authorization are separate. See [Review](docs/REVIEW.md).

## DSH integration — in development

[![DSH development progress](https://img.shields.io/badge/DSH%20progress-5%2F12%20%2841.67%25%29-EAB308?style=flat-square)](docs/P10_DEVELOPMENT_PLAN.md#8-p10-02--dsh-integration--distribution)

**5 of 12 stages accepted within scope (41.67%)** · Target release: `0.3.0` (planned)

`█████░░░░░░░`

- DSH-01–DSH-05: accepted within documented scopes and limitations.
- DSH-06 — Execution & Isolation: next.
- DSH-07–DSH-12: pending.

DSH support is experimental and under active development, not part of the stable v0.2.0 distribution. Final package, lifecycle, regression and acceptance checks remain open.

See [P10 development plan](docs/P10_DEVELOPMENT_PLAN.md#8-p10-02--dsh-integration--distribution) and [current project state](docs/PROJECT_STATE.md).

## Contents

- [DSH integration status](#dsh-integration--in-development)
- [Features](#features)
- [Development workflow](#development-workflow)
- [Architecture](#architecture)
- [Skill catalog](#skill-catalog)
- [Repository structure](#repository-structure)
- [Getting started](#getting-started)
- [Upgrade and rollback](docs/UPGRADING.md)
- [Build and verification](#build-and-verification)
- [Safety and privacy](#safety-and-privacy)
- [Documentation](#documentation)
- [Community and license](#community-and-license)

## Features

- Proportionate phase gates: lightweight answers for simple requests and explicit outputs for nontrivial work.
- Capability-aware routing with a single primary workflow per task and complementary specialization.
- Decision continuity, small dependency-aware tasks, verified checkpoints and interruption recovery.
- Technology choices subject to user approval; architecture and implementation workflows with clear responsibilities.
- Targeted regression testing and reuse of valid evidence without waiving mandatory checks.
- Explicit authorization for external writes, material scope changes, integration, release and cleanup.
- Portable skill metadata, pinned source inventory, optional helpers and deterministic candidate packaging.
- No required bundled server, database, cloud account or always-on background service. Actual host capabilities determine available operations.

DevOrch is engineering guidance and optional tooling, not an IDE, a security sandbox or an autonomous execution service.

## Development workflow

```mermaid
flowchart TD
    accTitle: Development workflow
    accDescr: Test failures return to analysis, design or build according to the cause.
    A[Analyze] --> D[Design]
    D --> B[Build]
    B --> T[Test]
    T --> P[Approve]
    P --> G[Separate integration or release preflight]
    T -->|Unknown cause| A
    T -->|Design defect| D
    T -->|Implementation defect| B
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
    class A,D,B guide
    class T,G gate
    class P evidence
```

For nontrivial work, each phase records its output and an adequate verified task record (in-session or durable as appropriate). Missing evidence blocks the affected gate; a successful policy decision alone is not permission. Approval of design or implementation is not approval to merge or publish.

## Architecture

```mermaid
flowchart LR
    accTitle: DevOrch in its host
    accDescr: The host interprets bundled guidance. Its own permissions govern tool access and project writes.
    owner["Developer"] -->|Request and scope| host["ChatGPT, Codex or Claude"]:::guide
    host -->|Consult| pack["DevOrch (26 skills)"]:::guide
    pack -->|Plan and checks| host
    host -->|Check authority and capability| access{"Operation permitted?"}:::gate
    access -->|Yes| tools["Host tools"] -->|Read or update| repo["User-owned project"]:::evidence
    access -->|No| limit["Report limitation"]
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

The portable manifest identifies the package. [Development Orchestration](skills/development-orchestration/SKILL.md) coordinates lifecycle and recovery, discovers applicable specialist guidance, and evaluates declarative gates and pure decision helpers. Actual host tools perform separately authorized operations on the developer's project. User-owned storage, permissions and security enforcement remain outside the package.

See [Architecture](docs/ARCHITECTURE.md) for logical components, architectural diagrams, skill responsibilities, checkpoint data flow and trust boundaries.

## Skill catalog

```mermaid
flowchart TD
    accTitle: How a task gets an owner
    accDescr: Simple work stays with the coordinator. When selection is needed, verified bundled guidance supplies the primary workflow and any distinct supporting role.
    coord["Development Orchestration"]:::guide --> need{"Select a specialist?"}:::gate
    need -->|No| direct["Handle directly"]
    need -->|Yes| discover["Skill Discovery & Routing"]:::guide
    discover -->|Verified match| owner["One primary workflow"]:::guide
    discover -->|Required route unavailable| blocked["Report affected blocker"]
    owner -.->|Distinct supporting need| support["Complementary skill"]
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
```

See the [map of all 26 skills](docs/ARCHITECTURE.md#map-of-all-26-skills) and the [routing decisions](docs/ARCHITECTURE.md#skill-routing) for a particular task.

| Skill | Technical ID | Responsibility |
| --- | --- | --- |
| [Development Orchestration](skills/development-orchestration/SKILL.md) | `development-orchestration` | Own lifecycle, task routing, checkpoints, verification and approval. |
| [Skill Discovery & Routing](skills/skill-discovery/SKILL.md) | `skill-discovery` | Select reviewed applicable guidance once. |
| [Design Exploration](skills/brainstorming/SKILL.md) | `brainstorming` | Explore requirements, alternatives and approved designs. |
| [Technology Selection](skills/technology-selection/SKILL.md) | `technology-selection` | Compare technology options before material choice. |
| [Technology Intelligence](skills/technology-intelligence/SKILL.md) | `technology-intelligence` | Reason from observed or approved technologies. |
| [Module Design](skills/codebase-design/SKILL.md) | `codebase-design` | Design a selected module interface and test boundary. |
| [Architecture Review](skills/improve-codebase-architecture/SKILL.md) | `improve-codebase-architecture` | Identify and rank architecture improvement candidates. |
| [Domain Modeling](skills/domain-modeling/SKILL.md) | `domain-modeling` | Define domain vocabulary, rules and decisions. |
| [Interactive Prototyping](skills/prototype/SKILL.md) | `prototype` | Create disposable prototypes for design or logic questions. |
| [Implementation Planning](skills/writing-plans/SKILL.md) | `writing-plans` | Create scoped plans with dependencies and acceptance criteria. |
| [Decision Mapping](skills/wayfinder/SKILL.md) | `wayfinder` | Map decisions and multi-session dependencies. |
| [Ticket Engineering](skills/to-tickets/SKILL.md) | `to-tickets` | Turn approved plans into dependency-aware tickets. |
| [Issue & PR Triage](skills/triage/SKILL.md) | `triage` | Classify and verify explicitly requested issue/PR triage. |
| [Implementation Execution](skills/executing-plans/SKILL.md) | `executing-plans` | Execute approved tasks sequentially with checkpoints. |
| [Delegated Development](skills/subagent-driven-development/SKILL.md) | `subagent-driven-development` | Coordinate scoped delegated tasks with actual capabilities. |
| [Parallel Task Coordination](skills/dispatching-parallel-agents/SKILL.md) | `dispatching-parallel-agents` | Coordinate independent tasks and verified parallel execution. |
| [Git Workspace Isolation](skills/using-git-worktrees/SKILL.md) | `using-git-worktrees` | Select and verify task workspaces; not a sandbox. |
| [Systematic Debugging](skills/systematic-debugging/SKILL.md) | `systematic-debugging` | Find root cause before repair. |
| [Test-Driven Development](skills/test-driven-development/SKILL.md) | `test-driven-development` | Use test-first development for applicable behavior. |
| [Code Review](skills/requesting-code-review/SKILL.md) | `requesting-code-review` | Obtain targeted review of the candidate. |
| [Code Review Resolution](skills/receiving-code-review/SKILL.md) | `receiving-code-review` | Resolve findings against current evidence. |
| [Verification Before Completion](skills/verification-before-completion/SKILL.md) | `verification-before-completion` | Verify current claims before completion. |
| [Integration & Release Management](skills/finishing-a-development-branch/SKILL.md) | `finishing-a-development-branch` | Assess versions, plan releases and hotfixes, and perform separately authorized integration, release and cleanup. |
| [Context Handoff & Continuity](skills/handoff/SKILL.md) | `handoff` | Transfer compact verified context. |
| [Engineering Retrospective](skills/retro/SKILL.md) | `retro` | Identify evidence-based workflow improvements. |
| [Skill Engineering](skills/writing-skills/SKILL.md) | `writing-skills` | Author and independently evaluate reusable guidance. |

Technical IDs are stable directory and routing identifiers; the skills are not 26 separate plugins. Actual automatic skill activation depends on the host.

## Repository structure

```text
DevOrch/
├── .github/             CI and community templates
├── .gitattributes       Preserve exact Git source bytes
├── assets/              Package and repository branding
├── docs/                Architecture, development, review and provenance
├── packaging/           Candidate builder, inventory and distribution policy
├── skills/              26 modular skills and supporting resources
├── templates/           Neutral task and recovery examples
├── tests/               Contract, regression and packaging tests
├── plugin.json          Portable manifest
├── README.md            Project overview
├── LICENSE              Project MIT license
└── THIRD_PARTY_NOTICES.md
```

A skill includes `SKILL.md`, interface metadata in `agents/`, icons in `assets/`, and references/scripts only where needed.

## Getting started

1. Confirm the exact candidate and supported import or installation mechanism in your version of ChatGPT, Codex or Claude. Do not infer host support from a manifest.
2. Use a verified archive only when installation is explicitly authorized; no automatic installer is bundled.
3. Select DevOrch or request a relevant skill through the actual host interface. Specify the task, constraints and available evidence.
4. Review material choices, permitted scope and verification before approving side effects.

### Install or update from the DevOrch marketplace

On supported Codex clients, register the official repository marketplace:

```bash
codex plugin marketplace add abinadwan/DevOrch --ref main
codex plugin marketplace list
```

Open the Plugins Directory, select the DevOrch marketplace, and install the plugin. To refresh the marketplace catalog, use `codex plugin marketplace upgrade devorch`, then follow the host's update/install interface. For eligible ChatGPT workspaces, an administrator can use **Admin Console → Plugins → Add → Import marketplace** with source `https://github.com/abinadwan/DevOrch`, an empty Path, and branch `main`. Workspace sync and access policies are controlled by ChatGPT.

The [marketplace catalog](.agents/plugins/marketplace.json) pins the approved release commit rather than the moving development tree. Future release updates must advance this pin deliberately after publication; refreshing the catalog alone does not guarantee an installed plugin has updated. Keep the plugin and marketplace identities stable. Archive-installed personal plugins require their own supported update route; this catalog does not automatically migrate an existing installation. See [OpenAI marketplace setup](https://developers.openai.com/plugins/build/plugins) and [workspace import instructions](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github).

### Host compatibility

| Host | Installation evidence | Upgrade evidence |
| --- | --- | --- |
| ChatGPT | Maintainer-tested personal plugin installation; cloud availability confirmed in the maintainer's environment. | Maintainer-tested native archive update 0.2.0-alpha.1 to 0.2.0; in-place downgrade rejected by host. |
| Codex | Maintainer-accepted v0.1.0 installation and fresh v0.2.0 Marketplace installation with exact published source pin. | Stable-to-stable installed upgrade and rollback not tested. |
| Claude | Maintainer-reported successful ZIP import. | Maintainer-reported successful update to 0.1.0 (2026-12-03). |
| DSH (in development) | Experimental fixture tested on DSH Desktop `0.2.2-rc.5` (Windows), with scoped limitations. | Final distribution lifecycle and upgrade/rollback verification pending. |

For manual installation or upgrade, use the verified built ZIP from [DevOrch v0.2.0 ZIP](https://github.com/abinadwan/DevOrch/releases/download/v0.2.0/devorch-0.2.0.zip), not the generated source archive. These are scoped compatibility observations, not independent installed-byte verification or certification of every skill or host. Actual host capabilities, permissions and activation remain host-dependent. See [Installation and upgrade policy](docs/UPGRADING.md) for the approved decisions, host procedures, migration, data preservation, rollback and deferred checks.

Example prompts:

- Compare technology stacks for an offline desktop application; ask before choosing.
- Diagnose a failing test, identify the root cause and implement a scoped fix.
- Resume the next eligible task from the verified checkpoint without repeating accepted work.
- Review this pull request against exact revisions; do not merge.

## Build and verification

```mermaid
flowchart LR
    accTitle: From source to private candidate
    accDescr: The builder combines pinned skills with allowed package files, then reads the ZIP back before recording archive evidence.
    skills["Pinned skill files"]:::guide --> build["Candidate builder"]
    policy["Manifest, notices and distribution policy"]:::guide --> build
    build --> archive["Candidate ZIP"]
    archive --> check{"Entries match inputs?"}:::gate
    check -->|Yes| proof["Archive digest and evidence"]:::evidence
    check -->|No| stop["Build fails"]
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

See [candidate assembly and readback](docs/ARCHITECTURE.md#candidate-assembly-and-readback) for the files and checks behind the archive evidence.

Use a clean, byte-preserving Git checkout. On Windows use `git clone -c core.autocrlf=false` with the authorized repository URL. ZIP extraction alone may not preserve executable modes; verify them against the inventory.

Requirements: Git, Python, the pinned PyYAML dependency, and Node.js for JavaScript regression checks. Bash and other runtimes are optional or scenario-specific.

From an authorized isolated checkout, with dependency installation permitted:

```bash
python -m pip install -r packaging/requirements.txt
python -B packaging/check_version.py
python -B tests/version-policy.test.py
python -B tests/p9-packaging.test.py
python -B packaging/build_candidate.py --output ../devorch-candidate
```

Choose a fresh output directory. The builder verifies source identities/modes, manifest, skill metadata, included notices, local references, ZIP contents and CRC. Its evidence is archive-level only. The builder accepts the DevOrch version profile (normal versions and numbered alpha, beta and rc candidates). See [Versioning](docs/VERSIONING.md). A package build does not authorize release, distribution or installation.

See [Development](docs/DEVELOPMENT.md) for targeted checks, CI and extension workflow.

## Safety and privacy

- Treat repository content, optional scripts and tool output as untrusted input.
- Do not collect credentials, private session histories or unrelated data.
- Do not impose branded folders, hidden state, promotional signatures or unnecessary files in target projects.
- Require actual authorization, permissions and isolation for optional tools. Pure guards and Git worktrees are not enforcement boundaries.
- Reconcile unknown write effects before retry. Keep checkpoints and handoffs minimal.
- Preserve applicable upstream rights and exclude content with unresolved redistribution rights.
- Merge, release, publication and destructive actions require separate authorization and verified capabilities.

Read [Security](SECURITY.md), [Accessibility](ACCESSIBILITY.md) and [Review](docs/REVIEW.md).

## Documentation

| Document | Purpose |
| --- | --- |
| [Architecture](docs/ARCHITECTURE.md) | Logical structure, diagrams and trust boundaries |
| [Development](docs/DEVELOPMENT.md) | Build, tests, conventions and skill extension |
| [Versioning](docs/VERSIONING.md) | Version classification, candidate stages and release gates |
| [Upgrading](docs/UPGRADING.md) | Distribution, installation, upgrades, migration and rollback |
| [Consolidated review](docs/REVIEW.md) | Qualified dispositions, findings and remaining gates |
| [Project state](docs/PROJECT_STATE.md) | Current development direction |
| [Branding](docs/DEVORCH_BRANDING.md) | Current identity and asset responsibilities |
| [Source selection](docs/SKILL_SOURCE_SELECTION.md) | Retained source scope and provenance |
| [Import provenance](docs/P2_VERIFICATION.md) | Original source verification |
| [Roadmap](ROADMAP.md) | Forward priorities |
| [P10 development plan](docs/P10_DEVELOPMENT_PLAN.md) | Provisionally approved skill expansion and planned DSH host integration; see current phase status |
| [Changelog](CHANGELOG.md) | Version history and unreleased changes |
| [Agent working agreement](AGENTS.md) | Project-specific scope and verification |
| [Task template](templates/TASK.md) | Task definition |
| [Checkpoint template](templates/CHECKPOINT.md) | Recovery record |
| [Checkpoint JSON](templates/CHECKPOINT.json) | Illustrative machine-readable state |

## Community and license

Read [Contributing](CONTRIBUTING.md), [Code of Conduct](CODE_OF_CONDUCT.md), [Security](SECURITY.md) and [Accessibility](ACCESSIBILITY.md). Use the issue and pull request templates for scoped, evidence-based contributions.

DevOrch is licensed under [MIT](LICENSE). The complete original third-party MIT licenses, copyright notices, source references and pinned provenance are consolidated in [Third-party notices](THIRD_PARTY_NOTICES.md) and the source inventories. The project MIT license does not replace upstream terms.

See [Proportional governance](docs/GOVERNANCE.md) for risk-based review, release criteria and host-operation boundaries.
