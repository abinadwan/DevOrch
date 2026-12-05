# Project state

Current source version: DevOrch 0.1.0 (released, public repository), 26 skills. Reviewed baseline: 0.1.0-rc.6, source `e9595e595d74ee082eb7c2e6f97a322d7a61f472`.

The owner chose forward development from the current integrated source. The original private audit repository preserves detailed prior records. The new repository was established privately from the vetted current tree with a fresh history. The first release was published and this repository is now public; historical audit materials remain private.

Current documentation and community files are consolidated. Third-party MIT notices are consolidated without changing original texts or skill source. Repository text references have been screened for upstream URLs; technical schema, project identity, loopback and synthetic test URLs are retained. Source byte preservation and CI trigger/artifact scope have been refined. A synthetic Git test verified line-ending normalization without the attributes rule and byte preservation with it (index, license and checkout). Native candidate packaging CI passed on the integrated version-policy baseline; subsequent changed candidates require applicable verification.

Version preparation: manifest, version guard, identity test and current documentation synchronized. Isolated Python 3.13.5 predicate test: previous RC-only predicate rejects 0.1.0; revised predicate passed 15/15 independent cases including supported RCs and invalid values. This was not execution of the full repository packaging suite.

Historical preparation: the private snapshot transfer and documentation corrections are complete at baseline `fb44c0e6f53abf11087379b9c33ced5408d842a8`. The D01–D06 version policy was integrated into develop in PR #1 at `fb23646dc68ec3c4767120d99d225805f509d1cc`. The integrated tree matched the tested feature candidate; GitHub Actions run 46949904869 passed the Linux and Windows packaging jobs. The owner approved integration based on the scoped source review and CI, without an external reviewer for that operation. The current manifest remains 0.1.0. This paragraph describes the pre-release baseline; see the release record below for the current status.

See [REVIEW.md](REVIEW.md) for the single review ledger, [Roadmap](../ROADMAP.md) and [Architecture](ARCHITECTURE.md). No integration, installation or release authorization follows from this document.

## Scope decision

Owner-approved RC-D01–RC-D13: [Proportional governance](GOVERNANCE.md). The 26 historical review scopes are closed for the first skill pack; host-dependent limitations remain recorded in REVIEW.md. Version 0.1.0 has been released; actual host-dependent capabilities remain outside blanket package release requirements.

## Published release

- [DevOrch v0.1.0](https://github.com/abinadwan/DevOrch/releases/tag/v0.1.0) published 2026-12-02 21:06 UTC; normal release, public repository.
- Immutable tag target: `b6051974bc55ac4387ef1a1b0df1ac05eb88bbf5`.
- Linux and Windows packaging CI passed on that commit ([run 46970270429](https://github.com/abinadwan/DevOrch/actions/runs/46970270429)).
- Verified plugin ZIP SHA-256: `4cb7e80c904769230256f9ed3c282aedd3f46149d251d4c65461a0bfdf9c8835` (178 files; 26 skills). See the release page for actual downloadable assets.
- This post-release documentation update does not change the published tag, archive, skill source or manifest version. Branch protection is an administrative follow-up; see the actual repository settings for effective protection.

## Distribution and upgrade documentation checkpoint

- DU-01: baseline reconciled on GitHub: develop `bad174da1c1fad778b138ae322432915f5bdb910`; main `0e5ec740f25a02a63ad875a3b6ba1e8c970e03b8`; both protected, public repository. Release asset and stable Marketplace pin remain v0.1.0.
- DU-02: approved UP-D01–UP-D10 recorded in [Upgrading](UPGRADING.md), aligned with README, versioning policy and Unreleased changelog. Acceptance: only documentation changes, no version/skill/Marketplace pin modification, host evidence scoped and deferred checks explicit.
- DU-03: integrate the documented candidate into develop, then main, only after mandatory CI and authorized PR gates. Verify resulting files, branch heads and CI; remove the merged temporary branch. Integration evidence resides in the repository PRs and CI runs.
- Deferred to next release: actual Marketplace version-to-version upgrade and rollback tests. No new release is authorized by this checkpoint.

## P10 planning checkpoint (2026-12-04)

- P10-DOC-01 — Record the owner-provisionally-approved [P10 development plan](P10_DEVELOPMENT_PLAN.md) in full (32 sections); maintain provisional targets and phase-specific decision confirmation for P10-D01–P10-D12.
- P10-DOC-02 — Align [Roadmap](../ROADMAP.md), README documentation links and this checkpoint. Scope: documentation only; branch `docs/p10-development-roadmap` from develop `4525f09498f8fdf00781861c683000dab69228cc`.
- P10-DOC-03 — Verify the four documentation files against the supplied plan and pinned baseline; review the PR into develop. Merge/release gates remain separate and require explicit authorization. The repository PR and commit are the verification record.
- Current released baseline: v0.1.0, 26 skills; no changes to skill source, manifest, Marketplace pin, published tag or artifact are authorized.
- Next executable phase: P10-00 — Development Readiness (PENDING; execution not started or authorized). P10-01–P10-09 and P10-FINAL remain planned. Confirm relevant decisions at phase execution and obtain the required authorization before work; retain deferred upgrade and rollback tests.

## P10-00 readiness execution checkpoint (2026-12-05)

RD-D01–RD-D04 approved by owner. Implementation and CI verified at `88cc18e87e8791390fc6ba389d2836bda7b0c281` (run 47518216767). See [readiness review](P10_READINESS.md) for routing coverage, overlap boundaries, protection and remaining gates. P10-00 is awaiting owner acceptance and authorized integration; P10-01 remains blocked. No standalone release or version change.
