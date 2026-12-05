# Version assessment

## Establish evidence before classifying

Identify the actual released baseline (package, version, immutable tag/registry identity and commit), the candidate ref or proposed change, affected consumers, documented public contracts, dependency constraints and current project versioning policy. The default branch, highest Git tag and current manifest are not automatically the latest relevant release. Reconcile conflicting sources; distinguish observed released, current source, proposed and approved versions. If no release exists, follow the approved initial-version policy; otherwise propose options, not an invented release history.

Compare the actual diff and consumer contracts: APIs, schemas, CLI, file/package interfaces, behavior, migration and dependency/host requirements. Commit labels and automated changelog output are clues, never decisive evidence. Unknown material compatibility or release identity blocks a definitive recommendation; name the missing facts and make any estimate explicitly provisional. Use valid existing review evidence; do not silently change policy or demand unrelated audits.

## Classification

Apply the verified project policy to actual compatibility, using the highest applicable impact across the batch. For a stable SemVer contract:
- PATCH: backwards-compatible correction; increment patch.
- MINOR: backwards-compatible functionality or deprecation; increment minor and reset patch.
- MAJOR: incompatible public contract change; increment major and reset minor and patch. Document affected consumers and migration even when labeled a fix.

For 0.x, SemVer does not guarantee a stable public API. Use the project's explicit early-development policy; if absent, explain alternatives and request a material policy decision rather than treating every change as compatible. DevOrch uses minor for breaking 0.x changes, with migration notes; compatible fixes use patch and compatible features use minor. Never infer approval for 1.0.0.

## Syntax and ordering

Validate core as three nonnegative ASCII decimal integers without leading zeros. General SemVer permits a hyphen-separated prerelease and plus-separated build metadata: each comprises nonempty dot-delimited ASCII alphanumeric/hyphen identifiers; purely numeric prerelease identifiers cannot have leading zeros. Build identifiers may have leading zeros. Reject whitespace, empty identifiers and nonconforming numbers. Compare core numerically, then prerelease:
- A normal version outranks any prerelease with the same core.
- Compare prerelease identifiers left to right. Numeric identifiers compare numerically; numeric sorts before nonnumeric; nonnumeric sorts lexically by ASCII. If all shared identifiers match, the shorter list sorts first.
- Build metadata does not affect precedence; equal precedence does not establish identical artifact/version identity.

DevOrch's narrower approved profile permits only normal versions or alpha.N, beta.N, rc.N suffixes with N >= 1 and no leading zeros; rejects build metadata. Other valid SemVer versions may therefore be invalid for DevOrch. Other projects can have different policies. Compare prerelease sequence numbers numerically (rc.2 precedes rc.10); do not sort version text lexically. Keep candidate identity and digest distinct from version precedence.

For an existing target, use the project's approved stage/sequence and check actual registry/tag availability; do not reuse an approved or distributed version for different contents. If new evidence changes target compatibility, revisit the target and its approval. A candidate is not a released version.

Return the baseline, candidate, policy, compatibility facts, classification, proposed version, migration/dependency implications, confidence, and unresolved evidence. A recommendation is read-only unless separate edits were requested and authorized.
