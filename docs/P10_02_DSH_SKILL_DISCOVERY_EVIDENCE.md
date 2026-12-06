# DSH-04 execution checkpoint

Owner approved the [design](P10_02_DSH_SKILL_DISCOVERY_DESIGN.md) at `6790b516d7b34836070ce5ea65ca8e5b681a5253` and authorized only isolated fixture checks and Desktop lifecycle tests conditional on prior evidence of profile isolation. DevOrch version 0.2.0 and canonical skill tree `74662e17a4f92de28628945364ec5798c464264d` were confirmed. Desktop file version reported 0.2.2-rc.5. Accepted DSH-01–03 evidence was reused.

## Local artifact and SD-01

Local lab archive `devorch-0.2.0-sd04-fixture.tgz` has SHA-256 `4b7edeb8dcf3b93c66eb5f81d8e52ddb0e5f604fe20d41e4506cdc4b48cbd623`, 2,351,285 bytes and 172 entries. The fixture was assembled offline from Git blobs using Python 3.12 tar/gzip with normalized metadata. All 164 skill paths were read from the pinned subtree and checked against the approved inventory. Archive readback matched each expected file's bytes and mode. It contains the preserved skills, original notices and supporting resources, plus three fixture-only files: `package.json`, `cordis.patch.yml` and `adapter.mjs`. The bundle declares exact `engines.dsh` and no package-manager dependencies or install/build scripts. The adapter resolves a module-relative absolute root, verifies directory membership and file hashes, and proposes mounting the existing native provider via its public package export. Import resolution from a manager-installed bundle and actual Cordis mount remain unverified. Do not install this artifact in a personal profile.

Node v26.10.0 parsed the adapter. Nine local resolver assertions passed across two runs: unrelated cwd, relative path, missing root, flat entry, unexpected nested entry, wrong ID, tampered body, missing resource, and escape via a real Windows junction. The first run passed eight assertions, then the sandbox denied junction creation. Native junction creation inside the isolated lab succeeded with reviewed escalation. The targeted retry proved the junction pointed outside the fixture and that the resolver refused it before mount. The separate manifest check accepted the target version and rejected a 0.2.1-rc.5 fixture value. These checks verified the local fixture and static contract, not DSH's native admission. The `triage` flag and the routing and triage references were present in the archive.

## Desktop isolation gate

Read-only inspection of the installed ASAR (package entrypoint `lib/main.js`) confirmed Desktop resolves its backend to `<DSH_HOME>/profiles/desktop`, but reads separate Electron `userData` for Desktop settings and other state, uses a logs path and invokes `requestSingleInstanceLock()`. The installed filesystem package metadata reports 0.2.2-rc.5 and a public module export; it does not establish an isolated Desktop launch or prove third-party bundle resolution. The installed entrypoint supplied no observed application-owned `--profile` / `--user-data-dir` handling in the inspected path. A DSH_HOME-only override cannot prove independence of Electron state, process ownership or first-start offline setup. Windows Sandbox was not discoverable from this shell. A fresh, isolated Desktop launch with both state roots owned by the fixture, a distinct process and verified offline startup was not established. Desktop was not launched for this run. No installation was attempted.

| Probe | Status | Evidence or outstanding test |
| --- | --- | --- |
| SD-01 | PASS for local/static scope | Archive plus local cases above. Native resolver/import/admission remains a Desktop gate. |
| SD-02 | BLOCKED | Independence gate stopped the operation before install. Saved install and live activation identity remain unknown. |
| SD-03 | BLOCKED | Both canonical native body/resource loads and cross-references depend on the isolated installed fixture. |
| SD-04 | BLOCKED | Canonical flag is present. Native human /triage injection and model-loader denial remain pending (HC-P02). |
| SD-05 | BLOCKED | Wrong local inventory and junction controls passed in SD-01. Actual provider-ID and scope/name collisions, including foreign triage and incomplete discovery, require the native fixture. |
| SD-06 | BLOCKED | No lifecycle operation ran. Native enable/disable/re-enable/removal and before/after removal diff remain pending. |

Zero Footprint observed for this attempt: filesystem fixture effects were confined to the external lab, and five sampled personal DSH manifest/config/lock paths matched their baseline hashes or absence afterward. The 16 staged deletions in DevOrch-Private were preserved. This evidence does not cover effects of a future install or removal. GitHub changes record evidence only.

Proposed follow-up for owner review: qualify the exact installed build in a disposable Windows VM or separate Windows test account with an independently verified offline startup path and a different Electron state root, DSH home and backend profile. Capture effective roots and process identity before any package mutation. Verify that the host-provided filesystem export resolves from the installed fixture without adding a network dependency. If supported mounting or offline startup fails, bring that specific contract conflict back for review. Retain the approved collision and invocation checks. DSH-04 stays open, DSH-05 remains pending and both delegation skills stay BLOCKED until DSH-06. Progress remains 3/12 (25%).

## Owner decision — shared-profile test strategy

The owner explicitly withdrew the independent Windows VM prerequisite for this DSH-04 run and authorized testing in the current DSH Desktop `0.2.2-rc.5` profile `desktop`. This supersedes the isolation gate above for this run only; it does not establish independent isolation or a clean install.

Before installation, inventory and capture the current bundles, providers, skills and relevant settings; prepare a secure local backup and verify a safe restoration procedure; qualify name/provider collisions; and match the exact approved fixture SHA-256. Keep backup contents and secrets outside Git and the evidence ledger. If any prerequisite is unknown, stop before mutation.

Use official DSH management for the owned fixture only. Preserve unrelated extensions, settings and user projects; do not bypass security or Single Instance. Retain SD-01 evidence. Execute SD-02–SD-06 only where the approved controls can be exercised without modifying unrelated extensions or leaving residue; stop on unexpected effects or unresolvable conflicts. Remove the owned bundle and compare resulting profile, provider and project state with baseline. Record all observations as shared-profile runtime evidence, not independent isolation or clean installation. No merge, release, version change or DSH-05 before owner review.

### Superseding execution authorization

The owner expressly waived independent isolation, the backup/restore prerequisite, and proof of absence of hidden collisions before install. The previous preflight below is historical. Authorized operations are native install, activation, disable, re-enable, and removal of the exact fixture, and synthetic invocation tests using the current model provider. Stop on unexpected effects or unprovable winning identity. Do not create collisions in the shared profile, change other providers, approve build hooks, or bypass host controls. Results are shared-profile runtime evidence only; clean install, isolation, upgrade and rollback remain separate.

### Shared-profile preflight (historical)

The owner-supplied original archive was readable at the authorized path and matched the recorded SHA-256, 2,351,285 bytes and 172 entries. This is an identity check, not a rerun of SD-01. Read-only Plugin Manager inventory and session-visible skills supplied partial baseline evidence. Presence and SHA-256 were checked for the profile manifest, lockfile, pnpm workspace configuration, and both Cordis configuration layers; the profile compatibility override file was absent. No profile file contents are recorded here.

A scoped check from the pinned checkout found no project `.dsh/skills` or `.agents/skills` root, no default DSH-home skill root, and no fixture ID matching a direct entry name in the default Agents-home skill root (nine entries, no reparse points). This is a path-name check only: it does not rule out an entry backed by different frontmatter, a custom root, or a runtime registration. The session-visible skill catalog and bundle listing do not establish all human-only, shadowed, and preset/runtime providers. A secure backup with a verified recovery procedure for the live profile has not been established. The installed manager documents limited rollback for some install failures, not a complete recovery guarantee after activation or removal. At that historical preflight, no installation, activation or removal was attempted. SD-01 remains PASS in its original scope.

### Authorized shared-profile run

The exact fixture SHA-256 was checked at use. Native DSH `plugin_manager` ran on Desktop `0.2.2-rc.5`, profile `desktop`. No model skill was loaded or submitted after the stop condition.

| ID | Expected | Observed evidence and side effects | Result |
|---|---|---|---|
| SD-01 | Approved static and local fixture contract | Original PASS retained; archive identity checked, not a test rerun. | PASS (local/static) |
| SD-02 | Admit and activate the exact bundle; prove provider, root and 26/25 counts | `install_bundle` on the local archive returned `devorch@0.2.0`, `enabled: true`, `application: applied`, pnpm exit 0. Session skill catalog gained fixture names. However pnpm reported `Packages: +1 -33` and `- DevOrch 0.0.0` as well as `+ devorch 0.2.0`; this unexpected output triggered stop and cleanup. The output alone does not prove a pre-existing bundle was removed. Provider/export resolution, absolute root and exact counts were not verified. Manifest and lockfile changed during install. | PARTIAL |
| SD-03 | Native loads with canonical bodies and reference resolution | Not executed after the stop; no provider/resource/body evidence or load effects. | BLOCKED |
| SD-04 | Model refusal and human `/triage` with canonical provenance | No invocation attempted after the stop; no invocation effects. | BLOCKED |
| SD-05 | Winning provider and provenance for all 26 names | Zero of 26 individually verified; no artificial collisions introduced. Earlier partial baseline remains applicable. | BLOCKED |
| SD-06 | Install, activate, disable, re-enable, remove and verify | Disable and re-enable skipped after the stop. Official `remove_bundle` for `devorch` returned `application: applied`, pnpm exit 0. Session catalog withdrew fixture names; fresh-session absence not independently tested. Readback found zero case-insensitive matching dependency or selection entries. All five sampled profile hashes (manifest, lock, pnpm workspace and two Cordis layers) matched preflight. Native operation logs were reported; cache/install-tree residue and full restoration were not verified. No manual deletion. | PARTIAL |

Recommendation: NO-GO for DSH-04 acceptance on this evidence. Before any retry, explain the package manager removal report and qualify a supported way to avoid unrelated dependency changes in the shared profile. This is not clean-install, isolation, upgrade, or rollback evidence. No writes to user projects were made by the test commands; the public checkout received only these authorized documentation changes, and the private staged deletion count remained 16. No DSH-05 progression.
