# Development guide

## Layout and prerequisites

Keep skills under `skills/<stable-id>/`; current technical documentation under `docs/`; legal texts in `LICENSE` and `THIRD_PARTY_NOTICES.md`; tests and fixtures under `tests/`; packaging inputs under `packaging/`. Use clean Git checkouts, preserving file modes and raw bytes. The repository `.gitattributes` disables automatic line-ending normalization to preserve pinned Git blobs. On Windows also set `core.autocrlf=false` and validate Git index/tree identities. If transferring a snapshot from a ZIP, restore executable Git modes from the skill inventory and verify exact blobs before accepting it; do not copy the old `.git` directory. Required build tools are Git, Python, pinned [PyYAML](../packaging/requirements.txt) and Node.js for JavaScript checks. Optional Bash/local tools require actual capability and authorization.

## Build a candidate

```bash
python -m pip install -r packaging/requirements.txt
python -B packaging/check_version.py
python -B tests/version-policy.test.py
python -B tests/p9-packaging.test.py
python -B packaging/build_candidate.py --output ../devorch-candidate
```

Use a fresh output location and inspect archive digest, counts, modes, CRC and evidence. The builder checks the DevOrch version profile (MAJOR.MINOR.PATCH with optional numbered alpha, beta or rc suffix), and records runtime/distribution authorization as false. See [Versioning policy](VERSIONING.md). Valid syntax alone does not establish candidate identity, readiness or permission.

## Targeted checks

Select affected units and mandatory checks. The following are existing commands, not newly executed results:

```bash
node tests/p4-recovery.test.mjs
node tests/p5-planner.test.mjs
node tests/p6-integration.test.mjs
node tests/p7-security.test.mjs
node tests/p9-r224.test.mjs
node tests/p9-r224-followup.test.mjs
node tests/p9-final-brand.test.mjs
node --test tests/p9-r222.test.mjs
python -B tests/p9-runtime.test.py
python -B tests/p9-presentation.test.py
python -B tests/technology-integration.test.py
python -B tests/p9-packaging.test.py
```

The [CI workflow](../.github/workflows/candidate-packaging.yml) uses pinned actions and read-only contents permission for Linux and Windows candidate packaging. PRs into main/develop and pushes to those branches trigger the applicable packaging workflow. Artifact uploads are restricted to private repositories; a public repository may run checks without publishing candidate ZIPs. The workflow currently checks PR source head, not the integrated tree; verify the current base and reviewed diff before integration. Preserve valid evidence; independent review and host/provider checks apply according to risk and the operation.

## Extend a skill

1. Define distinct purpose, scope, triggers, input/output and acceptance criteria.
2. Compare existing skills and preserve approved choices.
3. Add only necessary sources and host-supported metadata; keep stable technical IDs.
4. Verify exact upstream authorship, revision, license and file-specific terms for reused material.
5. Update routing, catalog where applicable, [skill inventory](../packaging/p9-source-inventory.json), relevant documentation and affected tests.
6. Evaluate affected behavior and obtain independent review when risk or actual policy requires it; record candidate, environment, result and limitations.
7. Obtain explicit integration and separate release authorization.

## Repository workflow

In the public repository, create coherent feature/fix/refactor/docs branches from develop; review through PRs and require applicable checks. Protect main and develop where supported. Follow [Proportional governance](GOVERNANCE.md) for routine manual versus automated/high-risk integration. Source-only protection is not atomic target protection; never bypass actual rules.

Current source: 0.2.0-alpha.1 (unreleased candidate; stable release v0.1.0). Historical reviewed candidate: 0.1.0-rc.6. Follow [Versioning policy](VERSIONING.md) for increment classification and prerelease stages; record breaking changes explicitly. See [Roadmap](../ROADMAP.md), [Contributing](../CONTRIBUTING.md) and [Review](REVIEW.md).
