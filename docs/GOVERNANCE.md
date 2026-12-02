# Proportional governance

Owner-approved RC-D01–RC-D13 (2026-12-02). Applies to the 0.1.0 package and its use; supersedes blanket platform-level requirements in historical review records, not applicable user/host policy or rights.

DevOrch is 26 engineering skills, templates and optional helpers, not a platform, sandbox, database, permission service or autonomous executor.

| Decision | Rule |
| --- | --- |
| RC-D01 | Host-wide isolation is not a publication prerequisite; check containment before actual risky execution. |
| RC-D02 | Verify durable storage when used or claimed; no mandatory storage provider. |
| RC-D03 | Zero-footprint concerns unsolicited DevOrch writes, installs, telemetry and transfers, not host-managed state. |
| RC-D04 | Verify the package and bundled executable interfaces; claim only demonstrated host capabilities. |
| RC-D05 | Honor actual repository rules; recommend protection where supported, not a universal prerequisite. |
| RC-D06 | Automated, concurrent or high-risk integration requires atomic protection or verified safe coordination. Routine explicitly directed manual integration uses current refs, applicable checks, reviewed diff, native PR merge with expected source head where available, disclosed and accepted residual target race, and immediate readback. |
| RC-D07 | Independent review is risk/policy-based; disclose self-review. |
| RC-D08 | Verify rights, provenance, notices and exclusions; independent rights review for material uncertainty or actual policy. Never distribute unresolved material. |
| RC-D09 | An adequate verified task record may be in-session or a portable handoff. Do not claim durable persistence. Reconcile actual state and pending effects after interruption. |
| RC-D10 | Block only the affected operation; continue independent authorized tasks. |
| RC-D11 | Native activation on every host is not required for package distribution; disclose unverified compatibility. |
| RC-D12 | Reuse valid evidence; run affected and actual required checks. |
| RC-D13 | Approval covering actual scope, effects and destination suffices; renew on material change or policy requirement. |

Low risk: explanations, reads, documentation; lightweight evidence. Medium risk: scoped code and routine repository changes; verify affected behavior, target and authorized effects. High risk: destructive, production, security-sensitive, sensitive data and public disclosure; concrete safeguards, appropriate review and explicit authorization. Classify actual impact, not skill name.

Package release requires exact version, tag, candidate, applicable checks, inventory, artifact digest, applicable rights/notices, privacy and public disclosure, bundled-content security, publication capability and explicit maintainer approval. Verify any invoked or advertised runtime capability, not unused host features. A release is not a platform certification.

A manual merge is a deliberately initiated, one-shot maintainer action, including an explicitly directed connector action, not autonomous or background integration. Respect actual rules; verify both refs and applicable checks before acting. Never claim source-head protection is atomic target protection. Read back PR, target and integrated parents/tree; reconcile unexpected changes or unknown effects before continuing. Never bypass protection, force push or auto-merge. Strict automated/high-risk guards remain unchanged.

Preserve historical results without reclassifying PARTIAL/BLOCKED/FAIL as PASS. Scope closure is not a fabricated test result. No repeated audit solely for optional unverified host capabilities.
