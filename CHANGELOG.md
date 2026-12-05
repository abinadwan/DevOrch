# Changelog

## Unreleased

## [0.2.0](https://github.com/abinadwan/DevOrch/releases/tag/v0.2.0) — 2026-12-05 (UTC)

- Extend the existing `finishing-a-development-branch` skill as Integration & Release Management with compatibility-based version recommendations, release planning/execution, monorepo and hotfix guidance. Preserve the technical ID and existing branch integration guards.
- P10-01: complete the owner-accepted behavioral evaluation (18 cases and 2 controls). Host upgrade, rollback and exact installed artifact verification remain pending.
- P10-00: validate the approved skill registry dynamically and generate deterministic proposed skill inventories for review.

- Document UP-D01–UP-D10, stable release-pinned Marketplace distribution, host-specific installation and upgrade procedures, manual ZIP fallback, migration and conditional rollback. Record maintainer-observed ChatGPT, Codex and Claude compatibility; defer Marketplace version-to-version upgrade and rollback testing to the next release.

- Align repository documentation with the published v0.1.0 release without changing its tag or packaged bytes.

## [0.1.0](https://github.com/abinadwan/DevOrch/releases/tag/v0.1.0) — 2026-12-02 (UTC)

- Apply RC-D01–RC-D13: scope package publication separately from host operations, use risk-based verification and review, preserve qualified evidence and allow lightweight task records and explicitly directed manual integration.

- Define the DevOrch SemVer 2.0.0 version profile, unified package version, numbered alpha/beta/rc stages and explicit manual release authorization. Generalize candidate naming validation without granting release rights; use plugin.json as the canonical version source and add read-only synchronization and candidate archive/tag consistency checks.

- Prepare current architecture, consolidated review, development guide, community standards and project identity.
- Consolidate both complete upstream MIT license texts and provenance in THIRD_PARTY_NOTICES.md; retain project LICENSE separately and validate the original license blob hashes during packaging.
- Preserve exact source bytes with repository Git attributes; extend packaging CI coverage to affected inputs and main/develop; restrict candidate artifact uploads to private repositories.
- Prepare version 0.1.0: synchronize manifest, candidate version guard, regression tests and current documentation.
- Integrate the versioning policy into develop with successful Linux and Windows candidate CI. Public release and actual host/runtime verification remain separate gates.

## 0.1.0-rc.6 — private development candidate

- Portable DevOrch package and Development Orchestration entrypoint.
- 26 modular engineering skills with qualified per-skill review dispositions.
- Phase gates, routing, decision continuity, checkpoint recovery and targeted verification.
- Deterministic private candidate packaging and pinned skill inventory, original MIT notices.
- Windows packaging validates index/tree modes and blobs; POSIX checks executable modes.
- Withdrawn integrations and unresolved third-party reference excluded from active source/package.

See [Review](docs/REVIEW.md) for scoped evidence and remaining gates. Historical details are preserved privately; v0.1.0 is a public skill-pack release, not complete runtime certification.
