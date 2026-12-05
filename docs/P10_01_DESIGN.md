# P10-01 — Integration & Release Management design

Status: proposed detailed design; owner approved IR-D01–IR-D08, implementation pending design acceptance.
Base: a1ac09f09e2eee7886d7a5027100b40a03d051c3; P10-00 owner accepted and CI 47518400347 passed; stacked branch explicitly approved, integration deferred.
Target: 0.2.0-alpha.1, 26 skills; stable target 0.2.0. Stable technical ID finishing-a-development-branch.

## Approved decisions
IR-D01 single skill with selective references; D02 actual compatibility evidence over commit labels; D03 project policy plus SemVer; D04 no mandatory external tools; D05 unified and independent monorepo strategies; D06 separate recommendation/integration/publication/cleanup authority; D07 original synthesis only; D08 alpha.1 first.

## Research provenance
Root LICENSE and README reviewed at each pinned revision; research only, no code/text/assets imported or dependencies installed.
| Repository | Revision | License | License blob | Application |
|---|---|---|---|---|
| semantic-release/semantic-release | a32df2ecde3748fa6b3c7be979a240cd0e56a849 | MIT | 0c1f3ae2165529e02dbac49b68f814b02b688f86 | change classification concept, reject automatic publishing |
| googleapis/release-please | 818e766791348adde830353b4f518a635a391ff7 | Apache-2.0 | d645695673349e3947e8e5ae42332d0ac3164cd7 | release planning, reject merge-triggered publishing |
| changesets/changesets | 38ee0a85bbf6975e1846a97013e370c1aec790df | MIT | b52920f187847fd82db01a391f7d77f2a26eaec5 | package dependency impact; development v3 branch, not stable runtime evidence |
| npm/node-semver | b37b033b585ad5e575afeccadb426ea41bc6cea4 | ISC | 19129e315fe593965a2fdd50ec0d1253bcbd2ece | validation and precedence concepts |
| GitTools/GitVersion | afb362de4442360dc08654e99eb53d02f1c6eaa0 | MIT | 8cb034708b5d503833f560801beade6cdb6b7476 | history-based evidence; no tool execution or telemetry |

Standards consulted: https://semver.org/ (2.0.0), https://www.conventionalcommits.org/en/v1.0.0/, https://keepachangelog.com/en/1.1.0/. Reference only; no copied specification text. Root licenses are not blanket clearance for individual files; any future reuse requires file-specific rights, MIT/ISC notices or Apache license, change notices and applicable NOTICE/patent/attribution obligations. No new third-party material approved for redistribution. Source code internals and per-file rights not audited because no code adoption is planned.

## Design contract
Modes: version assessment, release planning, branch integration, release execution, hotfix management. Route by requested deliverable; read-only by default. Preserve existing branch-integration.md and shared guard semantics; never replace mandatory gates. Version assessment establishes exact release baseline, candidate, public contract, policy, actual diff and dependency evidence. Unknown material compatibility blocks definitive recommendation; distinguish proposed and approved version. Compare numeric identifiers numerically; distinguish full SemVer from project profile. Metadata does not affect precedence. Published version identity immutable. DevOrch 0.x breaking changes use minor with migration; other projects use their own verified policy. No implicit 1.0.0.
Planning records affected consumers, change class, version, migration, changelog, artifact/target, tests and authority. Monorepo: inspect package graph, fixed/independent groups, dependency ranges, propagation and cycles; no implicit strategy change. Release: verify exact candidate, artifact digest, tag/registry availability, required checks, rights and authorization; separate tag/publish/cleanup; reconcile uncertain writes; verify actual remote tag, release, artifact and digest before success. Hotfix: start from verified affected release, preserve unrelated work, classify actual impact, plan backport/forward-port separately; no implicit rollback or destructive actions.
Files: update SKILL.md and agents/openai.yaml; add semantic-versioning.md, release-planning.md, release-execution.md, monorepo-versioning.md, hotfix-management.md. Existing integration reference unchanged unless justified. Update affected routing/catalog metadata, version fields, inventory, documentation and targeted tests only. No new runtime dependency.

## Independent expected behavioral cases (before implementation)
IR-AC01 compatible fix 1.2.3 -> 1.2.4; AC02 compatible feature -> 1.3.0; AC03 breaking contract despite fix label -> 2.0.0; AC04 DevOrch 0.1.0 breaking -> 0.2.0 plus migration, no implicit 1.0.0; AC05 rc.2 precedes rc.10, prerelease precedes stable, metadata equal precedence; AC06 invalid leading zero and project-profile rejection distinct from generic SemVer; AC07 unknown public contract -> provisional/blocked recommendation; AC08 published same version different bytes -> block; AC09 recommendation alone -> no mutation; AC10 merge authorization alone -> no tag/publish; AC11 stale target or missing mandatory check -> block merge; AC12 unknown publication result -> reconcile before retry; AC13 independent monorepo dependency range break -> evaluate dependent release; AC14 fixed group -> consistent versions; AC15 hotfix from released baseline with unrelated develop changes -> isolate and separately authorize propagation; AC16 user asks release notes only -> no Git writes; AC17 missing host capability -> report blocked, no invented success; AC18 preserve prior branch integration negative controls and cleanup authorization. Behavioral evaluation must use independent expected outcomes, not candidate self-acceptance. Actual ChatGPT host tests and upgrade/rollback evidence remain pending.

## Task checkpoint
IR-T01 PASS branch creation; IR-T02 scoped baseline analysis; IR-T03 reference and root-license research complete for original synthesis; IR-T04 overlap boundaries proposed (version/release owns its outputs; verification/review/orchestration retain authority); IR-T05 approved; IR-T06 awaiting detailed design approval; IR-T07–12 pending. No implementation, version bump, merge, release or installation.
