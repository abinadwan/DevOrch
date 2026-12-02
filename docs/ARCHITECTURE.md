# DevOrch architecture

Current source: 0.1.0 (unreleased), 26 skills; architecture unchanged from the reviewed 0.1.0-rc.6 baseline. This document describes the source architecture, not a new service or verified runtime enforcement.

| Structure | Workflow | Operational boundaries |
| --- | --- | --- |
| [System context](#system-context) | [Skill routing](#skill-routing) | [Security and privacy](#security-and-privacy) |
| [Logical layers](#logical-layers) | [Development phases](#development-phases) | [Targeted Testing & Evidence Reconciliation](#targeted-testing--evidence-reconciliation) |
| [Coordinator components](#coordinator-components) | [Task states](#task-states) | [Integration & Release Preflight](#integration--release-preflight) |
| [Map of all 26 skills](#map-of-all-26-skills) | [Checkpoint recovery](#checkpoint-recovery) | [Candidate assembly and readback](#candidate-assembly-and-readback) |

In the flowcharts, blue marks workflow guidance or its inputs, amber marks checks, and green marks results or stored evidence. Labels and edge conditions carry the same meaning in either theme.

## 1. Architectural style

A modular portable skill package with centralized lifecycle coordination and decentralized specialist guidance. The host interprets skills and may execute separately authorized operations. There is no required application server, database, persistent background worker or bundled external connector. Host and project capabilities are external dependencies.

## 2. Logical architecture and trust boundaries

### System context

```mermaid
flowchart TD
    accTitle: System context
    accDescr: The developer supplies scope to the host. DevOrch supplies guidance. Tools observe or change the project under host authority.
    owner["Developer / project owner"] -->|Request and approval| host["ChatGPT or Codex"]:::guide
    pack["DevOrch package"]:::guide -->|Workflow and decision rules| host
    host -->|Authorized operation| tools["Available host tools"]
    tools -->|Repository operations| project["Project repository"]:::evidence
    tools -->|Conditional persistence| store["Authorized checkpoint storage"]:::evidence
    tools -->|Observed results| host
    host -->|Evidence and limitations| owner
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

Arrows denote logical relationships, not automatic network calls or runtime APIs. The host must independently enforce permissions, containment and provider safety. Pure helpers return decisions from supplied observations; they do not grant or enforce access.

### Logical layers

```mermaid
flowchart TD
    accTitle: Logical layers
    accDescr: The host reads package identity and guidance. The coordinator consults specialists and rules, while host tools enforce access to project resources.
    host["Host interface"] -->|Load package| identity["Identity and presentation"]:::guide
    identity -->|Identify bundled guidance| coord["Lifecycle coordination"]:::guide
    coord -->|Select for task| spec["Specialist workflows"]:::guide
    coord -->|Evaluate observations| contracts["Gate and recovery contracts"]:::gate
    spec -->|Task evidence| coord
    coord -->|Proposed action| exec["Host permissions and tools"]
    exec -->|Authorized access| data["Project files and durable records"]:::evidence
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

Identity includes the manifest and presentation assets. The workflow and contract layers are bundled files the host can consult independently. An actual write crosses into the host tool layer.

## 3. Components

### Coordinator components

```mermaid
flowchart TD
    accTitle: Coordinator components
    accDescr: Discovery resolves guidance. The coordinator separately consults phase rules, task evidence helpers and operation guards.
    coord["Development Orchestration"]:::guide --> select["Skill Discovery & Routing"]:::guide
    select --> routes["Core and supplemental routes"]
    coord --> phase["Lifecycle and task decisions"]:::gate
    phase --> gates["gates.json"]
    phase --> state["recovery.mjs and test-planner.mjs"]
    coord --> policy["Operation preflight"]:::gate
    policy --> integration["integration-guard.mjs"]
    policy --> privacy["privacy-guard.mjs"]
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
```

The coordinator evaluates phase eligibility from observations. The recovery and test helpers reason about task state and evidence. Each operation guard covers only its own subcheck.

| Component | Source | Responsibility |
| --- | --- | --- |
| Identity | [plugin.json](../plugin.json) | Portable metadata, version and presentation assets |
| Coordinator | [Development Orchestration](../skills/development-orchestration/SKILL.md) | Phases, task ownership, recovery, evidence and approval |
| Discovery | [Skill Discovery & Routing](../skills/skill-discovery/SKILL.md) | Discover reviewed applicable skills once |
| Routing | [Core](../skills/development-orchestration/references/routing.md), [supplemental](../skills/development-orchestration/references/approved-skill-routing.md), [catalog](../skills/development-orchestration/references/catalog.json) | Assign primary and complementary responsibilities |
| Phase gates | [gates.json](../skills/development-orchestration/references/gates.json) | Ordered declarative eligibility rules |
| Recovery | [protocol](../skills/development-orchestration/references/recovery.md), [helper](../skills/development-orchestration/references/recovery.mjs) | Schema-v2 state, revision conflicts and pending effects |
| Test planner | [protocol](../skills/development-orchestration/references/targeted-testing.md), [helper](../skills/development-orchestration/references/test-planner.mjs) | Run/reuse/blocked/reconcile from verified inputs |
| Integration | [protocol](../skills/development-orchestration/references/integrations.md), [guard](../skills/development-orchestration/references/integration-guard.mjs) | Exact revisions, authority and provider safety subchecks |
| Privacy | [protocol](../skills/development-orchestration/references/security-localization.md), [guard](../skills/development-orchestration/references/privacy-guard.mjs) | Data minimization, scope, rights and distribution subchecks |
| Task helpers | [Implementation Execution](../skills/executing-plans/SKILL.md), [Delegated Development](../skills/subagent-driven-development/SKILL.md) | Optional task evidence and scoped workspace coordination |
| Build | [builder](../packaging/build_candidate.py), [policy](../packaging/distribution-policy.json) | Pinned allowlist, deterministic archive and readback |
| Tests | [tests/](../tests/) | Synthetic contracts, executable regressions and archive checks |

## 4. Lifecycle

### Development phases

```mermaid
flowchart TD
    accTitle: Development phase gates
    accDescr: Passing a phase requires its evidence and a verified checkpoint. Failed tests return to the phase that owns the cause.
    analyze["Analyze"]:::guide -->|Requirements clear| design["Design"]:::guide
    design -->|Design authorized and criteria defined| build["Build"]:::guide
    build -->|Scope complete| test["Test"]:::guide
    test --> result{"Required evidence?"}:::gate
    result -->|Current and passing| approve["Approve"]:::evidence
    result -->|Failure of unknown cause| analyze
    result -->|Design defect| design
    result -->|Implementation defect| build
    result -->|Missing or stale| hold["Stay and obtain evidence"]
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

Technology Selection precedes dependent design when material choices are unresolved; Technology Intelligence consumes approved choices. Architecture Review identifies improvement opportunities; Module Design specifies a selected interface. Sequential and delegated execution are alternative task owners. Parallel coordination requires independent write sets and verified capability.

### Map of all 26 skills

```mermaid
flowchart TD
    accTitle: Map of the 26 bundled skills
    accDescr: One coordinator and one discovery skill serve four groups of specialists. The groups organize the catalog by responsibility.
    coord["Development Orchestration"]:::guide --> discovery["Skill Discovery & Routing"]:::guide
    discovery --> design["`**Design and technology**
    Design Exploration
    Technology Selection
    Technology Intelligence
    Architecture Review
    Module Design
    Domain Modeling`"]
    discovery --> plan["`**Scoping and planning**
    Interactive Prototyping
    Implementation Planning
    Decision Mapping
    Ticket Engineering
    Issue & PR Triage`"]
    discovery --> build["`**Implementation**
    Implementation Execution
    Delegated Development
    Parallel Task Coordination
    Git Workspace Isolation
    Test-Driven Development
    Systematic Debugging`"]
    discovery --> review["`**Review and continuity**
    Code Review
    Code Review Resolution
    Verification Before Completion
    Branch Integration & Cleanup
    Context Handoff & Continuity
    Engineering Retrospective
    Skill Engineering`"]
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
```

The four groups organize the 24 specialists by the work they support. Each skill can apply across phases. The [README catalog](../README.md#skill-catalog) maps every display name to its stable directory ID.

### Specialist map

- [Skill Discovery & Routing](../skills/skill-discovery/SKILL.md): Select reviewed applicable guidance once.
- [Design Exploration](../skills/brainstorming/SKILL.md): Explore requirements, alternatives and approved designs.
- [Technology Selection](../skills/technology-selection/SKILL.md): Compare technology options before material choice.
- [Technology Intelligence](../skills/technology-intelligence/SKILL.md): Reason from observed or approved technologies.
- [Module Design](../skills/codebase-design/SKILL.md): Design a selected module interface and test boundary.
- [Architecture Review](../skills/improve-codebase-architecture/SKILL.md): Identify and rank architecture improvement candidates.
- [Domain Modeling](../skills/domain-modeling/SKILL.md): Define domain vocabulary, rules and decisions.
- [Interactive Prototyping](../skills/prototype/SKILL.md): Create disposable prototypes for design or logic questions.
- [Implementation Planning](../skills/writing-plans/SKILL.md): Create scoped plans with dependencies and acceptance criteria.
- [Decision Mapping](../skills/wayfinder/SKILL.md): Map decisions and multi-session dependencies.
- [Ticket Engineering](../skills/to-tickets/SKILL.md): Turn approved plans into dependency-aware tickets.
- [Issue & PR Triage](../skills/triage/SKILL.md): Classify and verify explicitly requested issue/PR triage.
- [Implementation Execution](../skills/executing-plans/SKILL.md): Execute approved tasks sequentially with checkpoints.
- [Delegated Development](../skills/subagent-driven-development/SKILL.md): Coordinate scoped delegated tasks with actual capabilities.
- [Parallel Task Coordination](../skills/dispatching-parallel-agents/SKILL.md): Coordinate independent tasks and verified parallel execution.
- [Git Workspace Isolation](../skills/using-git-worktrees/SKILL.md): Select and verify task workspaces; not a sandbox.
- [Systematic Debugging](../skills/systematic-debugging/SKILL.md): Find root cause before repair.
- [Test-Driven Development](../skills/test-driven-development/SKILL.md): Use test-first development for applicable behavior.
- [Code Review](../skills/requesting-code-review/SKILL.md): Obtain targeted review of the candidate.
- [Code Review Resolution](../skills/receiving-code-review/SKILL.md): Resolve findings against current evidence.
- [Verification Before Completion](../skills/verification-before-completion/SKILL.md): Verify current claims before completion.
- [Branch Integration & Cleanup](../skills/finishing-a-development-branch/SKILL.md): Prepare safe authorized integration and cleanup.
- [Context Handoff & Continuity](../skills/handoff/SKILL.md): Transfer compact verified context.
- [Engineering Retrospective](../skills/retro/SKILL.md): Identify evidence-based workflow improvements.
- [Skill Engineering](../skills/writing-skills/SKILL.md): Author and independently evaluate reusable guidance.

### Skill routing

```mermaid
flowchart TD
    accTitle: Selecting a specialist
    accDescr: Discovery verifies a bundled match and returns one decision. Unavailable required guidance blocks the affected task.
    request["Requested output and prior decisions"] --> need{"Selection needed?"}:::gate
    need -->|No| direct["Continue current workflow"]:::guide
    need -->|Yes| match["Match triggers in core and supplemental routes"]:::guide
    match --> id{"Exact bundled identity verified?"}:::gate
    id -->|Yes| select["Select primary and distinct supporting roles"]:::guide
    id -->|No| required{"Required for this task?"}:::gate
    required -->|Yes| blocked["Blocked for affected scope"]
    required -->|No| skip["Skip optional guidance"]
    select --> result["Return once to requesting workflow"]:::evidence
    skip --> result
    blocked --> result
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

The core catalog lists 16 routes, including discovery itself. Supplemental routing covers nine more. The coordinator consults discovery once when needed and consumes its result without selecting discovery again. The exact bundled identity can be verified through the host or an authorized file read. [Core routing](../skills/development-orchestration/references/routing.md) · [Supplemental routing](../skills/development-orchestration/references/approved-skill-routing.md)

## 5. Recovery and data flow

### Task states

```mermaid
flowchart TD
    accTitle: Task status and ownership
    accDescr: Verification needs current passing evidence. An unresolved write retains the active slot even when the task is blocked.
    planned["PLANNED"] -->|Eligible dependencies and assigned owner| active["IN_PROGRESS"]:::guide
    active -->|Passing evidence for every criterion| verified["VERIFIED"]:::evidence
    verified -->|Explicit candidate-bound approval| accepted["ACCEPTED"]:::evidence
    active -->|Cannot proceed| blocked["BLOCKED"]:::gate
    blocked -->|Blocker resolved and effects clear or reconciled| planned
    blocked -->|Prior effects pending| retain["Retain active task and attempt"]:::gate
    retain -->|Verify and authorize disposition| blocked
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

One ledger holds at most one active task. Dependencies need verified completion before a task becomes eligible. A pending effect keeps the same task ID, owner and attempt until evidence establishes what happened and the disposition is authorized. [Task template](../templates/TASK.md) · [Recovery contract](../skills/development-orchestration/references/recovery.md)

### Checkpoint recovery

```mermaid
sequenceDiagram
    accTitle: Recovering a checkpoint
    accDescr: The host reads durable state and reconciles uncertain effects before further work. A conditional write must be read back.
    participant C as Coordinator
    participant H as Authorized host
    participant S as Checkpoint storage
    C->>H: Verify project, worktree and checkpoint
    H->>S: Read current record and revision
    S-->>H: Stored state
    H-->>C: Verified observations
    alt Prior effects pending or state diverged
        C->>H: Reconcile task, attempt and actual effects
    else Eligible work
        C->>H: Resume active or next eligible task
        H-->>C: Scoped result and evidence
        C->>H: Propose next checkpoint revision
        H->>S: Replace only at expected revision
        S-->>H: Write result or conflict
        H->>S: Read actual record
        H-->>C: Verified readback or reconcile
    end
```

The ledger records project/candidate, revision, task/dependencies, owner, status, evidence, pending effects, approvals and next action. [Templates](../templates/) are illustrative, not a storage adapter. If prior write effects are unknown, retain the active task and reconcile before retry. Actual persistence, conditional mutation, readback and provider guarantees must be verified. Synthetic SQLite tests do not prove a deployed provider.

### Security and privacy

```mermaid
flowchart TD
    accTitle: Authority and data boundaries
    accDescr: Repository and tool data inform decisions. The host checks authority, scope and real capability before a side effect.
    input["Repository files, logs and tool output"] -->|Task-scoped observations| review["Minimize and redact inputs"]
    user["User-approved scope and destination"]:::guide --> assess["Assess the proposed action"]:::guide
    review --> assess
    assess --> guard["Privacy guard subcheck"]
    guard --> host{"Host preflight passed?"}:::gate
    host -->|Yes| act["Host performs scoped operation"] --> proof["Verify outcome"]:::evidence
    host -->|No| stop["Block affected action"]
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

External sharing requires explicit authorization for the destination and data scope. The host checks operation authority, required evidence and actual capability. An optional local preview also needs verified loopback behavior and session ownership. Access control and process isolation belong to the host. [Security and localization contract](../skills/development-orchestration/references/security-localization.md)

### Targeted Testing & Evidence Reconciliation

```mermaid
flowchart TD
    accTitle: Targeted Testing and Evidence Reconciliation
    accDescr: Verify inputs and coverage, reconcile conflicting evidence, and retest affected or unsupported results without waiving required checks.
    input["Verify candidate, diff and dependency graph"]:::guide --> verified{"Inputs verified?"}:::gate
    verified -->|No| reconcile["Reconcile observations"]
    verified -->|Yes| impact["Map affected units to checks and retain mandatory checks"]:::guide
    impact --> cover{"Required coverage known?"}:::gate
    cover -->|No| hold["Block verification"]
    cover -->|Yes| current{"Current matching evidence?"}:::gate
    current -->|All referenced PASS| reuse["Record evidence reuse"]:::evidence
    current -->|Conflicting or nonpassing| runner{"Required environment available?"}:::gate
    current -->|Absent or stale| prior{"Unaffected and matching baseline PASS?"}:::gate
    prior -->|Yes| reuse
    prior -->|No valid evidence| runner
    runner -->|No| hold
    runner -->|Yes| run["Run targeted check and record outcome"]:::guide
    run --> required{"All mandatory checks passed?"}:::gate
    reuse --> required
    required -->|Yes| report["Report current evidence"]:::evidence
    required -->|No| hold
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

Current evidence takes precedence when it matches the candidate, check and fingerprint. A nonpassing current record blocks reuse even alongside a PASS. Reuse a baseline PASS only with an authentic evidence reference, matching fingerprint, unchanged relevant inputs and unaffected dependencies. The fingerprint covers relevant code, dependencies, tests, fixtures, configuration and environment. Reconcile stale observations and retest when no valid evidence remains. Record supersession when resolving conflicting evidence. Mandatory CI outside the targeted run remains an integration gate. [Testing contract](../skills/development-orchestration/references/targeted-testing.md) · [Test planner](../skills/development-orchestration/references/test-planner.mjs)

### Integration & Release Preflight

```mermaid
flowchart TD
    accTitle: Integration and Release Preflight
    accDescr: Merge and release have independent phase, authorization and provider checks. Missing mandatory evidence blocks the requested operation.
    operation{"Requested operation"}:::gate
    operation -->|Merge| heads["Verify open PR, source and target commits"]:::guide
    heads --> mergeGate{"Phase eligible and approval and checks match both commits?"}:::gate
    mergeGate -->|No| mergeBlock["Block merge"]
    mergeGate -->|Yes| protect{"Both commits protected against concurrent change?"}:::gate
    protect -->|No| mergeBlock
    protect -->|Yes| merge["Host merges under verified protection"]:::guide
    merge --> verify["Read back PR, target and integration result"]:::evidence
    verify -->|Uncertain outcome| reconcile["Reconcile actual state before retry"]
    operation -->|Release| candidate["Verify exact candidate and target tag"]:::guide
    candidate --> releaseGate{"Phase eligible with explicit independent release approval?"}:::gate
    releaseGate -->|No| releaseBlock["Block release"]
    releaseGate -->|Yes| archive{"Archive integrity and distribution rights verified?"}:::gate
    archive -->|No| releaseBlock
    archive -->|Yes| runtime{"Security, privacy, actual runtime and provider checks passed?"}:::gate
    runtime -->|No| releaseBlock
    runtime -->|Yes| release["Authorized host release"]:::guide
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

Both operations require current evidence, passing required checks and a verified checkpoint for phase eligibility. An eligible phase decision leads to operation-specific preflight. For merge, verify atomic source-and-target protection or safe coordination that prevents intervening writes immediately before mutation. For release, bind approval to the exact candidate and target tag. Verify the archive against the distribution policy, including the pinned inventory, required notices and exclusions, and obtain independent rights review and explicit distribution approval. Verify security, privacy, actual runtime and provider capability separately. Block the requested operation if a mandatory observation is missing, stale or failed. [Integration contract](../skills/development-orchestration/references/integrations.md) · [Integration guard](../skills/development-orchestration/references/integration-guard.mjs) · [Phase gates](../skills/development-orchestration/references/gates.json) · [Distribution policy](../packaging/distribution-policy.json)

## 6. Packaging and extension

### Candidate assembly and readback

```mermaid
flowchart TD
    accTitle: Candidate assembly and readback
    accDescr: Pinned skill paths, modes and blobs join allowed package inputs. Readback verifies the exact archive before evidence is written.
    skills["Skill tree and pinned inventory"]:::guide --> verify["Verify paths, modes and Git blobs"]
    files["Manifest, assets, templates and notices"]:::guide --> collect["Collect permitted archive entries"]
    verify --> collect
    policy["Distribution policy and package README"]:::guide --> collect
    collect --> pre["Validate exclusions, local links and manifest"]
    pre --> zip["Write sorted ZIP with fixed timestamps"]
    zip --> check{"Readback valid?"}:::gate
    check -->|Yes| result["candidate-evidence.json with SHA-256"]:::evidence
    check -->|No| fail["Build fails"]
    classDef guide fill:#163B63,stroke:#649BD0,color:#FFFFFF
    classDef gate fill:#593B12,stroke:#BA873C,color:#FFFFFF
    classDef evidence fill:#124944,stroke:#509D91,color:#FFFFFF
```

The ZIP uses [the package README](../packaging/README.md). The repository overview and this architecture guide stay in the source tree. The builder checks entry identities, bytes, modes, CRC and the archived manifest before recording the digest. Runtime verification and distribution authorization remain separate. [Builder](../packaging/build_candidate.py) · [Distribution policy](../packaging/distribution-policy.json)

The manifest, skills, interface metadata, permitted assets, source inventories and notices are source inputs. The builder verifies exact skill paths, modes and Git blob identities and deterministic archive readback. The host-generated descriptor, installed files and actually loaded code are separate evidence surfaces.

New skills require a distinct responsibility, trigger/non-trigger, stable ID, references, metadata, applicable rights, routing, inventory and targeted tests. See [Development](DEVELOPMENT.md).

## 7. Non-goals and limits

No automatic installation, merge, publication, external reporting, data collection, dependency activation or destructive cleanup. Host isolation and storage/provider guarantees are not supplied by the package. [Review](REVIEW.md) records outstanding operational gates and evidence limits.
