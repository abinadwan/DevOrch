# DevOrch installation and upgrade policy

Owner-approved decisions UP-D01–UP-D10. Current stable release: [v0.2.0](https://github.com/abinadwan/DevOrch/releases/tag/v0.2.0). This guide documents distribution and upgrade procedures; it does not authorize a release or installation. See [Versioning](VERSIONING.md).

## Approved decisions

| ID | Policy |
| --- | --- |
| UP-D01 | GitHub Releases is the official source for published DevOrch versions and their verified release archives. |
| UP-D02 | Keep the technical plugin and marketplace identity `devorch` stable across upgrades. |
| UP-D03 | Upgrade the complete package as one version, not individual bundled skills. |
| UP-D04 | Prefer the host's native update mechanism where available and supported for that installation. |
| UP-D05 | Keep a verified release ZIP available as the manual installation/update fallback. |
| UP-D06 | Skills must not initiate or perform updates without explicit user authorization. |
| UP-D07 | Preserve user-owned data, project files, settings and records/checkpoints; do not erase or migrate them silently. |
| UP-D08 | Document breaking changes and required migration steps before distribution. |
| UP-D09 | Rollback is conditional on host support; do not promise a native downgrade or automatic recovery. |
| UP-D10 | Keep stable releases and experimental prereleases separate; prereleases require explicit opt-in. |

## Distribution and compatibility evidence

| Host | Installation | Upgrade |
| --- | --- | --- |
| ChatGPT | Maintainer-tested personal plugin installation; cloud availability confirmed in the maintainer's environment. Eligible workspace marketplace import is a separate administrator-controlled route. | Native update available in the tested context; formal upgrade acceptance deferred. |
| Codex | Marketplace installation of v0.1.0 accepted by maintainer; displayed version, DevOrch identity, 26 skills and repository link checked. | Marketplace refresh/update procedure documented; actual version-to-version upgrade deferred until a subsequent release. |
| Claude | Maintainer-reported successful ZIP import. | Maintainer-reported successful update to 0.1.0 on 2026-12-03. |

These are scoped maintainer observations, not independent verification of installed file hashes, universal host availability, or functional certification of every skill. Runtime permissions and actual activation remain host-dependent. No new installation tests are performed for this documentation update.

## Before installing or updating

1. Identify the existing host, installation channel, plugin identity and installed version. Read the destination release notes, compatibility limitations and migration instructions.
2. Choose the official stable release unless explicitly opting into a prerelease. Check the published tag, source commit and archive SHA-256 against the release record. Do not substitute GitHub's automatically generated source ZIP for the built plugin archive.
3. Preserve user-owned records and any required host-specific backups through supported mechanisms. If a change risks data loss or requires migration, stop until the user approves the documented plan.
4. Use only an authorized, supported host installation/update mechanism; do not run the skill pack as an installer. Verify the resulting version and identity before resuming work.

For v0.1.0, the released source is `b6051974bc55ac4387ef1a1b0df1ac05eb88bbf5` and the built archive is `devorch-0.1.0.zip`, SHA-256 `4cb7e80c904769230256f9ed3c282aedd3f46149d251d4c65461a0bfdf9c8835`. Release build evidence: [Linux and Windows CI](https://github.com/abinadwan/DevOrch/actions/runs/46970270429).

Example local archive verification:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath ./devorch-0.1.0.zip
```

```bash
sha256sum devorch-0.1.0.zip
```

Compare the complete digest to the official release record; a mismatch blocks installation.

## Host procedures

### ChatGPT

For a personal archive-based installation, use the plugin import/update interface available in the account, selecting the complete verified package and the existing DevOrch identity where supported. Do not assume a marketplace listing will migrate a personal installation. If the native update option is unavailable, use the supported manual route only after checking data preservation and obtaining authorization.

For an eligible managed workspace, an administrator can use **Admin Console → Plugins → Add → Import marketplace** with repository `https://github.com/abinadwan/DevOrch`, empty Path and branch `main`. Use the workspace's native sync and deployment controls; eligibility, access policies and availability vary. Workspace sync does not establish that each user's installed instance has changed.

### Codex

Register the official marketplace once in a supported client:

```bash
codex plugin marketplace add abinadwan/DevOrch --ref main
codex plugin marketplace list
```

Open the Plugins Directory, select DevOrch and install it. For a future released update, refresh the catalog:

```bash
codex plugin marketplace upgrade devorch
```

Then use the client's native update/install interface where supported. Refreshing the catalog is not proof that an installed instance has updated. Verify the resulting version, identity, skill inventory and repository link. See the [marketplace setup reference](https://developers.openai.com/plugins/build/plugins).

### Claude

Use the Skills interface available to the account. Import the verified release ZIP and use the host's supported update or replacement mechanism for the existing installation when available. Keep the package unified and preserve user settings/data; do not delete an old installation before confirming the impact and obtaining authorization. The maintainer reported successful installation and update to 0.1.0; exact installed archive hash was not independently inspected.

### Manual fallback

Download the built ZIP from the official release, verify its digest and follow the host's supported import or update procedure for the existing installation. Manual ZIP distribution remains available even where native updating is unsupported; the ability to import/replace is host-dependent. Do not leave duplicate active installations intentionally or uninstall an existing plugin merely to force an update.

## Post-update verification and recovery

- Confirm provider/host, version, `devorch` identity where exposed, DevOrch display name, expected skill inventory (26 for v0.1.0 and v0.2.0), and official repository link where exposed.
- Check that user-owned project data and records remain intact. Verify the changed behavior with a targeted, authorized smoke check; do not repeat unaffected historical skill reviews.
- If the host does not expose required evidence, record the limitation instead of claiming a successful upgrade. If an update has an unknown outcome, inspect actual installed state before retrying.
- Rollback: stop using the affected changed version; identify the previously verified release and restore it through the host's supported downgrade/import mechanism if available, with explicit authorization. Verify the restored identity, version and data. If downgrade or data restoration is unsupported, report the blocker; never promise or force rollback.
- The published v0.1.0 and v0.2.0 ZIPs were downloaded from their public release URLs. Both matched their recorded SHA-256 digests, passed ZIP integrity checks and contained the devorch manifest with the expected version and 26 skills. The v0.1.0 ZIP remains available as a rollback input where the host can import it. Native Marketplace upgrade from v0.1.0 to v0.2.0, rollback and installed artifact verification are tracked separately and remain open.

## Maintainer release and Marketplace sequencing

Follow [Versioning](VERSIONING.md): prepare, verify and obtain approval for the next release candidate, publish the immutable tag and verified ZIP, then deliberately update the [marketplace catalog](../.agents/plugins/marketplace.json) to the exact approved **published release commit** using an authorized PR and mandatory checks. Keep the marketplace/plugin IDs stable; never pin a moving branch or publish experimental builds to the stable catalog. Confirm the new pin, release identity and catalog availability before requesting host updates. Record release notes, compatibility changes, migration and rollback limitations in the changelog. The stable catalog pins v0.2.0 at `dbf1002ebf008988226162c4ff5e842e97b77345`.
