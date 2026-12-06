# P10-02 — DSH research and architecture checkpoint

Date: 2026-12-06. Status: DSH-01 source research completed within scope; owner review pending. No implementation or candidate approval.

## Frozen baseline

- DevOrch source: `2b7d16f3278f2456316e5a9d4f3d5071f43ec7b3`, branch `feature/p10-02-dsh-integration`, canonical version 0.2.0, 26 approved skill IDs. Stable v0.2.0 release and Marketplace pin unchanged.
- [Develop post-merge CI 47639117058](https://github.com/abinadwan/DevOrch/actions/runs/47639117058): package and windows-packaging both success. Reuse this baseline evidence; not evidence of a new DSH build.
- DSH reference: [dsh-v0.2.2-rc.5](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.2-rc.5), published 2026-11-18; tag resolves directly to commit `9c2670d3bce5275e0d1610272958121af87787bb`, tree `6ec0fcdcaf38bdf8ffa6675e30b036dc104a1ece`. The earlier study of newer master is superseded for target-version claims.
- Comparison only: DSH-ABINADWAN-Plugins-Suite at `46694eaeb5dfa32fa6ccd44f5cdc298b9cad09f2`, package version 1.2.0. Not a dependency of DevOrch.

## Owner-approved architectural decisions (2026-12-06)

These are preliminary architecture decisions; detailed adapter design, implementation, candidate, integration and publication require separate gates.

| ID | Decision |
| --- | --- |
| DSH-D01 | One DevOrch repository for all hosts. |
| DSH-D02 | No permanent DSH branch; use the current feature branch and normal develop/main integration. |
| DSH-D03 | Root package.json and cordis.patch.yml for DSH, with isolated integration files as needed. |
| DSH-D04 | One canonical skills/ tree; no separately maintained copies. |
| DSH-D05 | Independent allowlisted ZIP and DSH distribution artifacts. |
| DSH-D06 | Unified version; plugin.json remains canonical under VERSIONING.md. |
| DSH-D07 | Separate DSH tests and targeted existing-host regression. |
| DSH-D08 | One GitHub release with distinct artifacts and digests; no automatic publication. |
| DSH-D09 | Minimal integration code and dependencies. |
| DSH-D10 | Zero Footprint: no unsolicited project writes, settings changes, installs, telemetry or transfers; authorized host-managed package/profile state is distinct. |

## Pinned source findings

| Area | Evidence and implication |
| --- | --- |
| Bundle declaration | [Base manifest](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/packages/bundle/base/package.json) uses dsh.bundle.patch pointing to cordis.patch.yml; [app boot](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/packages/boot/app-boot/README.md) describes ordered patch layers, relative insert module paths, and engines.dsh compatibility checks. Root package layout is feasible in principle. |
| Install and update | [Plugin manager](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/packages/boot/plugin-manager/README.md) and [install-spec](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/packages/boot/plugin-manager/src/install-spec.ts) support registry, local path, Git and tarball specs; native Git update requires a full commit and unchanged repository/path origin, and a newer manifest version. A branch/tag is not an equivalent pinned update spec. Tarball install support does not establish native tarball update eligibility. |
| Native skill discovery | [Filesystem provider](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/packages/skill/skill-filesystem/README.md) supports direct child name/SKILL.md, kebab-case name and required description, invocation flags, customSkillDirs, unique providerName and includeDefaultRoots. [Implementation](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/packages/skill/skill-filesystem/src/index.ts) resolves configured directories using Node path.resolve; relative config is not automatically package-relative. It returns a directory resourceBase. |
| Registry and invocation | [Skill registry](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/packages/skill/skill/README.md) supports provider registration/disposal, runtime registration and scope/rank duplicate resolution; a nearer scope can shadow silently. [Tool skill](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/packages/skill/tool-skill/README.md) loads exact names and provides resource-base guidance. [Base patch](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/packages/bundle/base/cordis.patch.yml) mounts registry, filesystem provider and tool-skill; actual user profile still must be checked. |
| Owner suite reference | [Manifest](https://github.com/abinadwan/DSH-ABINADWAN-Plugins-Suite/blob/46694eaeb5dfa32fa6ccd44f5cdc298b9cad09f2/package.json) and [patch](https://github.com/abinadwan/DSH-ABINADWAN-Plugins-Suite/blob/46694eaeb5dfa32fa6ccd44f5cdc298b9cad09f2/cordis.patch.yml) demonstrate root package, explicit files/exports and distinct row IDs. [Humanizer entry](https://github.com/abinadwan/DSH-ABINADWAN-Plugins-Suite/blob/46694eaeb5dfa32fa6ccd44f5cdc298b9cad09f2/plugins/humanizer/index.js) registers one embedded skill with a module-relative file read; not evidence that copying its approach preserves DevOrch's 26 directory resource bases or invocation flags. |
| Lifecycle and authority | Plugin manager documents profile-wide persistence, in-process Host code outside workspace sandbox, approval and separate build-script approval, failure/restore limits and restart-required outcomes. No universal rollback or atomic update guarantee. |

### DevOrch static skill-format check

Read all 26 registered SKILL.md files from the frozen DevOrch commit in two batches of 13. Checked text frontmatter boundaries, exact name matching the approved directory ID, and a present description key with a nonempty first value. All 26 met these limited checks; 25 use name/description only, while triage additionally declares disable-model-invocation: true. Preserve that flag: the target DSH source excludes it from model-facing catalogs/loaders while leaving human invocation enabled by default. Do not require 26 model-visible skills; expect 26 package entries, 25 model-invocable and 26 human-invocable if no shadowing or other host restrictions. This is a static text check, not a YAML-parser run, full reference audit, native activation or DSH-03 behavioral compatibility acceptance.

## Licensing and provenance

- [DSH root LICENSE](https://github.com/deepseek-ai/deepseek-harness/blob/9c2670d3bce5275e0d1610272958121af87787bb/LICENSE): MIT, Copyright (c) 2026 DeepSeek, Git blob `c1f7a78e89e4e4dc7b86664c3b3c76eb5eee1785`. Filesystem provider and base manifests at the same revision declare MIT.
- [Owner suite LICENSE](https://github.com/abinadwan/DSH-ABINADWAN-Plugins-Suite/blob/46694eaeb5dfa32fa6ccd44f5cdc298b9cad09f2/LICENSE): MIT, Copyright (c) 2026 abinadwan. DevOrch root LICENSE is MIT; preserve existing THIRD_PARTY_NOTICES.md and both approved/historical provenance inventories.
- Research only: no upstream source, snippets, assets or dependencies copied into DevOrch, no third-party code executed. Original integration design is preferred. If any actual material is adapted or bundled, identify exact source path/revision and applicable per-file/dependency license, record modifications and preserve required notices before distribution. Root MIT is not blanket clearance for all transitive dependencies. Final dependency/rights audit is deferred until exact design and package inventory exist.

## Adapter options for design review (not approved)

| Option | Assessment |
| --- | --- |
| Add customSkillDirs to existing provider | Smallest config change but risks replacing user config, cwd-relative path resolution, and shared provider ownership. Not preferred. |
| Distinct filesystem provider, includeDefaultRoots false, absolute installed package skills root | Preferred design direction. Preserve native parser, directory resource bases and flags; distinct provider/entry IDs, no mutation of existing provider. Verify supported mounting API and disposal. A tiny module-relative adapter may be required; do not assume relative YAML config resolves to package root. |
| Register 26 runtime skills directly | Possible API, but requires preserving metadata, invocation policy and resource base and changes priority behavior; avoid duplicating native parser. |
| Copy skills into .dsh/skills or user home | Not preferred: duplicate source, ownership/cleanup and project-write risks. |

Proposed distribution: pinned Git commit as primary native Git install/update route; deterministic .tgz as separately verified installation fallback; npm publication is not required or authorized. Preserve package name across updates; final package identity, exact engines.dsh range (start with tested 0.2.2-rc.5), provider ID, mount and collision handling require design approval. Do not silently override or invoke same-name skills from a different package. No broad host compatibility claim.

## Remaining gates and next task

DSH-01 research outputs are recorded; request owner review. DSH-02 capability matrix next, then DSH-03 per-skill KEEP/ADAPT/BLOCKED audit. DSH-04 must verify actual mount/path resolution, catalog identity and duplicate handling, both routing skills and cross-skill references, triage invocation policy and clean disable/remove. DSH-08 must prove independent archive allowlists, shared skill bytes/IDs, canonical version, rights, digests, no unexpected scripts or files; DSH-09 native lifecycle and DSH-10 targeted regression remain NOT RUN. Do not change manifest, skills, release, Marketplace or host configuration at this checkpoint.
