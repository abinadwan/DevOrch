# DevOrch versioning policy

Status: D01–D06 approved by the owner; implementation integrated into develop and verified by native Linux and Windows CI on the integrated baseline. The current package version is declared in plugin.json; this policy does not bump it. No tag, publication or installation is authorized by this policy.

## Decisions

| ID | Decision |
| --- | --- |
| D01 | Follow [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html). |
| D02 | `plugin.json` field `version` is the single canonical package version. Current-version references are derived or checked against it. |
| D03 | Support numbered alpha, beta and rc prerelease stages. |
| D04 | One package version for all bundled skills. Stable skill IDs are not independently versioned packages. |
| D05 | Explicit, candidate-bound approval and manual release; no automatic publication. |
| D06 | Change the version when preparing a named candidate or release, not for every commit, branch or task. |

## Compatibility contract

The documented public compatibility surface comprises stable skill identifiers and supported invocation contracts, documented workflow outcomes and mandatory gates, portable manifest/package interfaces, documented checkpoint and task/evidence schemas, and documented helper interfaces exposed to consumers. Changes that remove or alter these contracts incompatibly count as breaking changes. Do not claim stability of host features or storage/provider guarantees that have not been verified. Before declaring 1.0.0, review and approve the precise public contract and its supported environments independently.

| Change | Version classification |
| --- | --- |
| Compatible fix or documentation correction in a released package | PATCH |
| Compatible capability, new skill or deprecation | MINOR |
| Breaking change during 0.y.z | MINOR, with explicit breaking-change and migration notes |
| First stable compatibility contract | 1.0.0, separately approved |
| Breaking change after 1.0.0 | MAJOR |

For a batch, use the highest applicable change classification. Increment minor with patch reset to zero; increment major with both minor and patch reset to zero. During initial 0.y.z development, these increment rules are DevOrch policy, not a SemVer stability guarantee. Changes before the first approved 0.1.0 release remain under Unreleased unless a new target is approved.

## Candidate naming and stages

The accepted DevOrch package naming profile is `MAJOR.MINOR.PATCH`, optionally followed by `-alpha.N`, `-beta.N` or `-rc.N`. Core numbers are non-negative ASCII decimal integers without leading zeros; N starts at 1 and increases without leading zeros. Other SemVer-compatible suffixes and build metadata are outside this project's candidate naming profile; existing rejection of build metadata is retained. Store build identity as the candidate commit and archive SHA-256 instead. The builder checks this restricted profile, not the full SemVer grammar or precedence of prior releases.

For one target version, alpha precedes beta, beta precedes rc, and all prereleases precede the normal version. Compare numeric identifiers numerically, not as strings. Stages may be skipped when the applicable evidence and approvals permit. A changed named prerelease prepared for approval receives a new identifier; never replace an already distributed or approved version with different contents. Internal private CI snapshots of the current unreleased source remain distinct by commit and digest; they are not published versions.

Example: 0.2.0-alpha.1 → 0.2.0-beta.1 → 0.2.0-rc.1 → 0.2.0-rc.2 → 0.2.0.

## Preparation and publication

1. Determine the affected compatibility surface, highest increment, target version and approved stage. Record fixes, additions, deprecations and breaking changes in Unreleased; keep historical released records immutable.
2. When preparing an approved version, reconcile manifest value, archive filename, candidate digest and human-facing version records. Update the canonical manifest only when preparing an approved version. Synchronize current-version documentation and the README badge, then run the read-only checker. Preserve historical references. Never silently bump a version or rewrite an existing tag.
3. Verify exact candidate, applicable checks, current evidence, adequate task record, archive contents, notices, rights, privacy, bundled-content security and publication capability. Apply independent review and actual runtime checks when risk, claimed capability or policy requires them; see [Proportional governance](GOVERNANCE.md). The builder is archive-only; neither valid syntax nor CI is release permission.
4. Obtain explicit maintainer approval for the candidate, exact proposed tag (convention: v followed by the package version), release notes, destination and distribution scope. Verify the tag is unused and the approved candidate/digest and version agree; block conflicting or unknown observations.
5. Publish manually only when every applicable gate is verified; then read back the tag, release and artifact identity. Reconcile unknown outcomes before retry. Never retag or overwrite a published version. Record the approved release in the changelog.

See [Development](DEVELOPMENT.md), [Review](REVIEW.md), [distribution policy](../packaging/distribution-policy.json), [phase gates](../skills/development-orchestration/references/gates.json) and [integration contract](../skills/development-orchestration/references/integrations.md). Apply operation-specific gates under proportional governance; never bypass actual user or host rules.

## Distribution and upgrade policy

The owner-approved [UP-D01–UP-D10 policy](UPGRADING.md) governs host installation, native updates, manual ZIP fallback, data preservation, migration and conditional rollback. GitHub Releases is the official published source. Keep the canonical `devorch` identity and one complete package version; stable and experimental distribution remain separate. Breaking changes require explicit migration notes. No automatic update from within skills is authorized.

After a future stable release is approved, published and read back, update the [Marketplace catalog](../.agents/plugins/marketplace.json) in a separate authorized, checked integration to pin the exact published release commit. Never advance the stable catalog to unreleased development or prerelease commits. Verify catalog identity and pin, then request host-native updates or use the verified ZIP where appropriate. Catalog refresh alone is not installed-version evidence. The v0.2.0 catalog pin follows this process. The owner accepted P10-01 closure with qualified lifecycle evidence: ChatGPT alpha-to-stable archive update and fresh Codex Marketplace installation verified within their observed scopes; tested ChatGPT in-place downgrade blocked by host. Stable-to-stable Marketplace upgrade, other rollback paths and installed-byte verification remain untested or unverified. Published tags remain immutable.

## Implementation status

The implemented policy generalizes the existing candidate syntax guard and its regression tests, and records the approved decisions. No external dependencies or upstream source code are added. D02 is approved. The read-only checker verifies version synchronization and candidate archive/tag consistency, not release authorization. Applicable CI and risk-based review are required before integration; publication requires applicable package release checks.

## Read-only validation

Run with the existing packaging dependencies:

```bash
python -B packaging/check_version.py
python -B tests/version-policy.test.py
```

The checker verifies the designated current-version fields in README (including the Shields.io badge URL and alt text), architecture, development guide, project state, roadmap, security and llms.txt against plugin.json. It requires a single Unreleased changelog heading; historical versions and examples remain unchanged. Shields.io prerelease hyphens in the badge path are doubled. Synchronize references explicitly when preparing a version; no automatic bump or release is performed.

For a built candidate, supply all four arguments together from a clean checkout:

```text
python -B packaging/check_version.py --candidate <full-HEAD-SHA> --tag v<manifest-version> --archive <candidate-zip> --evidence <candidate-evidence.json>
```

This verifies the checkout identity, proposed tag text, filename, SHA-256, size, skill inventory, archive contents and embedded manifest against the current source and archive-only evidence. It does not query remote tags, authorize release, publish, or prove operational, security, privacy or rights gates. Before a manual release independently verify actual remote tag availability, changelog release entry, exact candidate and all applicable evidence and approvals. A mismatch blocks the requested action; a successful consistency check is not release approval.
