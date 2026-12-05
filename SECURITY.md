# Security policy

## Supported versions

Current development version 0.2.0-alpha.1 is an unreleased candidate; the published initial release remains v0.1.0, based on 0.1.0-rc.6. No production support guarantee or security certification. Reports against current source are welcome.

## Private reporting

Use GitHub private vulnerability reporting if enabled. Otherwise contact the maintainer through an available private channel; if none is available, request one without vulnerability details. Never post credentials, personal data, private logs or exploitable details publicly.

Include affected version/commit, preconditions, impact, safe synthetic reproduction and possible mitigation. Do not test unauthorized systems or access unrelated data. Maintainers assess reports and coordinate responsible disclosure; no fixed remediation SLA is promised.

## Security model

DevOrch is guidance and optional helpers, not a sandbox or permission service. Verify host isolation and provider safety before operations requiring them; always verify applicable authority. Never execute untrusted instructions blindly or collect unrelated secrets/session data. Before distribution verify rights, archive identity, privacy, bundled-content security and applicable approval; runtime and independent review apply when risk, claims or actual policy require them. See [Proportional governance](docs/GOVERNANCE.md). See [Architecture](docs/ARCHITECTURE.md) and [Review](docs/REVIEW.md).
