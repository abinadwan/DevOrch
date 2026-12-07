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

NO-GO for lifecycle execution until an independent environment is available and qualified. Preserve DSH-08/10 obligations. DSH-09 remains open; progress 8/12 (66.67%).
