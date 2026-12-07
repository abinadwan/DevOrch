# DSH-09 — Controlled native verification checkpoint

Owner approved DSH09-D01–D06 and D09-T01–T06 subject to independent environment qualification; no upgrade/rollback execution authorized. Baseline `3c081f52b092a239bbd8fc16527d399ef6e33294` matched local and remote; implementation parent `5457f05f72d2011ce011148738028e53ce60f744`; canonical source `fb41698bcf1200a711fdd5dac97903b84b62b465`. Approved local archive `devorch-0.2.0-dsh-development-fb41698bcf12.tgz` read back at 2,366,146 bytes and SHA-256 `1cee3c4350005873dc17c307bff6c97a8a5de035338c2296dbac17879b98ce6c`. Reused accepted inventory (175 members, 164 skill files); no rebuild or runtime test of this archive.

## Environment gate — BLOCKED

Current Windows Desktop `0.2.2-rc.5` is the shared `desktop` profile. Read-only shipped Desktop entrypoint inspection confirmed `requestSingleInstanceLock`, backend under `DSH_HOME/profiles/desktop`, and separate Electron `userData` consumers including settings and operation journals. No supported Desktop profile/instance override was established in the inspected path; changing home or cwd alone is insufficient. `WindowsSandbox.exe` was not found as a command or at the checked System32 path; availability not established. Hyper-V `Get-VM` inventory returned Access denied; this does not establish that no VM exists. No feature enabled, no guest provisioned or launched, no escalation attempted. Recommend an owner-provided dedicated Windows VM or an already available Windows Sandbox qualified on the exact build. Verify independent home, Electron data, package dependencies/lock/selection, provider state, synthetic workspace, process ownership and absence of shared credentials or configuration before installation. Do not substitute the shared profile.

| Test | Result |
|---|---|
| D09-T01 | BLOCKED at environment gate; no admission, installation, activation or installed dependency resolution. |
| D09-T02 | BLOCKED; no winning-source observations for any of the 26 names. Static inventory is not a live catalog. |
| D09-T03 | BLOCKED; no final-artifact invocation or collision exercise. DSH-04 fixture evidence remains historical. |
| D09-T04 | Design only; no execution authority or approved version pair. |
| D09-T05 | BLOCKED; no installation to remove, fresh-session absence or before/after integrity comparison. |
| D09-T06 | BLOCKED; no package entry/details screenshots or observed icon rendering. |

## D09-T04 — proposed separate test

Propose privately prepared `devorch@0.3.0-alpha.1` and `devorch@0.3.0-alpha.2` (strictly increasing, not reserved). Use an owner-approved accessible private Git origin and identical package subpath, two immutable full commit refs holding the package-ready trees, including generated files. Record both commit IDs and both reference TGZ SHA-256 values after separate approval/build; none exist for this proposed pair yet. Verify that DSH actually saved an eligible pinned Git dependency and reports `update: git`; local TGZ admission does not establish native update eligibility. Install the older version then request the newer with exact pinned origin/path and expected identity. Capture selection, activation and installed bytes for each before/after; preserve unrelated dependency manifests, lock, install-tree evidence and configuration. Requesting the older version via the forward route is expected to be refused and leave state unchanged. No native user-directed downgrade established; HMR update may remove/reinstall the prior package after failure, which is conditional failure recovery, not arbitrary rollback. If separately authorized, test official removal and reinstall of the exact preserved earlier artifact as manual recovery, or restore the qualified guest snapshot. Preserve journal and compare saved/live state before retrying any unknown result. No tags, remote test branches, builds or publication in this checkpoint.

The independent-environment gate above remains blocked. The owner subsequently authorized the limited shared-profile run below; this does not waive clean installation, independent isolation or deferred lifecycle requirements.

## Shared-profile runtime verification

On Windows Desktop `0.2.2-rc.5`, profile `desktop`, the approved 2,366,146-byte TGZ matched the SHA-256 above. Six unrelated direct dependencies and their selections were recorded, together with 134 observable installed package manifest fingerprints and five profile hashes. No sampled package-management lock/run marker or visible DevOrch package collision was found before install; hidden providers were not ruled out. The current Cordis patch fingerprint, not an earlier historical value, was used. Fingerprints are not backups; official manager recovery is partial.

| Test | Disposition and observed evidence |
|---|---|
| D09-T01 | PASS within shared-profile scope: official manager accepted `devorch@0.2.0` and reported `applied` (pnpm exit 0, operation-ouXNmY, no manager warnings or restart required). Saved dependency pointed to the approved TGZ and selection was present. All 175 expected installed files matched the artifact inventory. The details screenshot showed the exact adapter Running; native skill loads corroborated the effective host export resolution, provider registration and absolute installed skill roots. No separate live registry readback. Clean installation and isolation remain BLOCKED. |
| D09-T02 | PARTIAL: 26/26 canonical entrypoints matched installed bytes, and all 25 expected names appeared in the current model-facing catalog. Native `skill` returned the installed resource bases for `development-orchestration` and `skill-discovery`. Human injection independently identifies `triage` on its human surface. The remaining model-facing names lacked per-name winning-source evidence; catalog visibility is not source identity. A separate cross-cwd resource traversal was not captured in this run. |
| D09-T03 | PARTIAL overall: model `skill('triage')` explicitly refused model invocation. Maintainer-reported human `/triage` was corroborated by the fresh-session Trajectory, event 11 (installed resource-base injection). Event 170 returned `bug` / `needs-info` with application version, screen, reproduction and error details requested. The final classification step (events 165–170) had no tool call or file modification operation; this does not characterize earlier steps. Synthetic provider/skill conflicts BLOCKED, not attempted. |
| D09-T04 | NOT RUN; upgrade, rollback and previous-version reinstallation remain outside authorization. Proposed alpha pair remains unreserved. |
| D09-T05 | PARTIAL: before official removal, 175/175 bytes and exact saved archive source were rechecked, with no sampled active marker. Removal reported `applied`, exit 0 (operation-WqZRUn). Dependency, selection and installed directory disappeared; current catalog withdrew the names. The maintainer verified fresh-session absence of both routing names and `/triage` suggestions only. No separate provider registry inventory or full fresh-session skill enumeration. Four of five profile hashes and all 134 observed package manifest fingerprints matched baseline. Cordis patch changed after removal; full configuration integrity and separate synthetic workspace fingerprint comparison not established. |
| D09-T06 | PASS within supplied visual scope: owner-supplied Installed and details screenshots show the DevOrch icon, no generic bundle fallback or visible metadata diagnostic, and details show `devorch` v0.2.0, Running adapter and the approved local archive path. Tied to the archive fingerprint and 175 installed hashes above. No claim about hidden diagnostics. Display Name and Description polish deferred to DSH-11; no package change. |

During install only the observed DevOrch manifest was added to the 134-entry package fingerprint set; unrelated declaration/spec and selection comparisons showed no differences. The manifest and lock changed as expected during install and matched baseline afterward. `pnpm-workspace.yaml` and base Cordis also matched afterward. The Cordis patch matched immediately after install but changed by final readback: baseline SHA-256 `9e1bbd086d0dd74e31176b81ff99ad7ab3cf3511fdde8fa71c2482fd111f54f2`, final `a75b0e2e538c155fb515d82e66ec226d62bd464b62ff37e9d12eec5e01d7f681`; no sampled DevOrch text match in final patch. Exact edit and cause are unverified; no restoration, restart, repeat or manual cleanup. Native operation logs remain. This is shared-profile evidence only, not complete restoration or dependency byte integrity. DSH-09 stays open at 8/12 (66.67%); owner review required, no DSH-10.

## Evidence readback after interruption

At resume, the removal log still reported `- devorch 0.2.0`; dependency, selection and install path were absent, with no sampled lock/run marker. All 134 observed unrelated package manifests and four profile fingerprints again matched baseline. The Cordis patch still matched the previously observed post-removal digest (not the pre-install digest). No test or package operation was repeated. The two visual artifacts are retained in the conversation, not in Git: Installed list `sha256:66bf5c6f0259b798a22c19d6eaa612dcda8df42805956415e11f5a9a52cbdd88`; details `sha256:a10cb4f9721808ebc4b86a4bc77591e2284c3345b663f60aa1aa089dbfc4fab6`.

### Skill source matrix

Expected source for each row: `devorch-filesystem`, installed bundle `skills/<ID>/SKILL.md`. All 26 files matched the archive on disk; this does not fill the winning-source column. Visibility refers to the observed model catalog or, for triage, the tested invocation surfaces.

| Technical ID | Visibility | Observed winning source / result |
|---|---|---|
| brainstorming | Model | Not verified |
| codebase-design | Model | Not verified |
| development-orchestration | Model | Installed DevOrch resource base via native loader — verified |
| dispatching-parallel-agents | Model | Not verified |
| domain-modeling | Model | Not verified |
| executing-plans | Model | Not verified |
| finishing-a-development-branch | Model | Not verified |
| handoff | Model | Not verified |
| improve-codebase-architecture | Model | Not verified |
| prototype | Model | Not verified |
| receiving-code-review | Model | Not verified |
| requesting-code-review | Model | Not verified |
| retro | Model | Not verified |
| skill-discovery | Model | Installed DevOrch resource base via native loader — verified |
| subagent-driven-development | Model | Not verified |
| systematic-debugging | Model | Not verified |
| technology-intelligence | Model | Not verified |
| technology-selection | Model | Not verified |
| test-driven-development | Model | Not verified |
| to-tickets | Model | Not verified |
| triage | Human; model refused | Installed DevOrch resource base in human injection — verified on human surface |
| using-git-worktrees | Model | Not verified |
| verification-before-completion | Model | Not verified |
| wayfinder | Model | Not verified |
| writing-plans | Model | Not verified |
| writing-skills | Model | Not verified |

## Final read-only reconciliation

Readback at local `d1bd30bf860661d52301b5688bb3f870508922a4` (parent `690580b55a94757ab52fd82b775ba7d0e3130bdb`, remote `3c081f52b092a239bbd8fc16527d399ef6e33294`) confirmed the same post-removal Cordis patch digest. The saved baseline holds digests, package manifest fingerprints and selections, not the previous YAML bytes. No copy matching the pre-install digest was found among the three profile files named `cordis.patch.yml*` (including the current file), or a separate patch candidate in the task workspace. Digest mismatch establishes different bytes, not which bytes or whether semantics changed. Read-only YAML composition of the current file succeeded (sequence root); no scalar matched `devorch`, `customSkillDirs` or `providerName` case-insensitively. This is not a runtime inventory or proof that unrelated configuration is semantically unchanged.

Installed Plugin Manager `lib/index.js` lines 3091–3113 and 3235–3260 show deselection updating the profile manifest, reloading, checking that contributed rows are no longer active, and then running package removal and publishing/reloading. This path does not directly serialize the profile Cordis patch. Individual plugin toggles can persist patch overrides, but no evidence attributes this digest difference to a toggle, ordinary formatting, or another specific write. Exact configuration diff and cause remain unknown; no restoration or host mutation attempted.

The saved bundle selection sequence matches baseline exactly, with no DevOrch dependency or install directory and no sampled run marker. No independent live per-provider inventory or all-26 ownership observation was available via this session's supported read interfaces; no skill was invoked. Fresh-session absence remains limited to the maintainer's previous three-name observation. Preservation of unrelated live providers and exact patch semantics remain unverified. D09-T05 stays PARTIAL; all other dispositions remain unchanged.

### Proposed DSH-10 deferred matrix (not executed or approved by this record)

| Original ID | Deferred criterion and evidence |
|---|---|
| D09-T01 | Qualify independent Desktop roots and process, then prove clean installation and activation of an exact digest in that environment. |
| D09-T02 | Verify the remaining per-name winning sources via supported runtime evidence, bound to provider and installed bytes; cover cross-cwd resource resolution. |
| D09-T03 | Exercise synthetic provider and name conflicts only in a qualified environment. Observe actual winner and fail closed on unknown ownership; do not claim enforced protection without proof. |
| D09-T04 | On separately approved versions and immutable supported origin, verify native upgrade, distinguish downgrade refusal from native rollback capability, and test authorized manual recovery separately with before/after state readback. The proposed alpha pair is not reserved. |
| D09-T05 | Read back the full fresh-session provider/skill state and unrelated provider/selection/configuration integrity from a verified before/after baseline, including patch bytes and semantics. |

## Owner scoped closure

The owner accepted candidate `8f89961550e1dd9589c6fe91cc40850ec127a266` and closed DSH-09 — ACCEPTED WITH LIMITATIONS. Progress: 9/12 (75%). Existing test dispositions stand, without reruns. Shared Desktop `0.2.2-rc.5` evidence does not prove independent isolation or clean installation. Winning-source and post-removal provider/skill inventories are incomplete. Synthetic conflicts remain blocked; native upgrade and manual recovery were not tested and native rollback is unverified. The owner accepted the unattributed Cordis digest difference without inferring full configuration restoration or authorizing host changes. The deferred matrix above is carried into DSH-10 design without waiving any final gate.
