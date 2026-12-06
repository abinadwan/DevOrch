# Roadmap

Current source: 0.2.0 (published stable [v0.2.0](https://github.com/abinadwan/DevOrch/releases/tag/v0.2.0)); derived from the reviewed 0.1.0-rc.6 baseline. Future releases remain subject to applicable approval and verification.

| Stage | Objective |
| --- | --- |
| Preparation (complete) | Current source, architecture, documentation and community standards |
| Private snapshot (complete) | Transfer vetted current tree without old Git history |
| Initial release (complete) | v0.1.0 published; applicable release checks passed |
| Public transition (public) | Repository public; confirm effective branch protection in settings |
| Continued development | Scoped fixes, usability and distinct new skills |

## P10 — Skill Expansion & Consolidation

Status: PROVISIONALLY APPROVED (2026-12-04); roadmap amendment approved 2026-12-05. P10-00 integrated; P10-01 stable v0.2.0 published, behavioral tests owner-accepted and closed (18/18 acceptance IDs, 2/2 controls PASS; evidence limitations retained), qualified lifecycle evidence accepted and stage closed by owner on 2026-12-06 (host downgrade restriction and unverified paths retained); P10-02 next for research and design; later phases planned. See the full [P10 development plan](docs/P10_DEVELOPMENT_PLAN.md). The owner will discuss and finalize each applicable decision at execution time. No skill changes or new releases are authorized by recording this roadmap.

| Phase | Skill | Action | Target Version | Skills |
|---|---|---|---|---:|
| P10-00 | Development Readiness | Preparation | Baseline | 26 |
| P10-01 | Integration & Release Management | Extend | 0.2.0 | 26 |
| P10-02 | DSH Integration & Distribution | Host Expansion | 0.3.0 | 26 |
| P10-03 | Business & Requirements Analysis | Create & Consolidate | 0.4.0 | 27 |
| P10-04 | Systems Analysis | Create | 0.5.0 | 28 |
| P10-05 | Design Exploration | Extend | 0.6.0 | 28 |
| P10-06 | Design System | Create | 0.7.0 | 29 |
| P10-07 | Interactive Prototyping | Extend | 0.8.0 | 29 |
| P10-08 | Visual Design Review | Create | 0.9.0 | 30 |
| P10-09 | Technical Diagram Design | Create | 0.10.0 | 31 |
| P10-10 | Security Assessment | Create | 0.11.0 | 32 |

P10-00 is the integrated readiness checkpoint; P10-FINAL is program closure after P10-10, not an additional skill. Versions and counts above are provisional targets (26 baseline skills, six new and three extended, one host-expansion stage; target 32). Each functional phase has its own branch and targeted acceptance gates; final version numbers, integration and publication require the applicable approvals. Review overlap and licensing before adopting sources. See [Review](docs/REVIEW.md), [Architecture](docs/ARCHITECTURE.md) and [Versioning](docs/VERSIONING.md).

P10-02 targets DSH adoption through local skill discovery, capability-aware execution, independent distribution packaging and native lifecycle tests, while retaining a single skill source and existing host compatibility. DSH support is planned, not verified. The owner approved the roadmap amendment on 2026-12-05: insert P10-02 (DSH integration) after P10-01; former P10-02–P10-09 become P10-03–P10-10, with target releases shifted by one minor version. Existing skill technical IDs and historical evidence IDs remain unchanged. This is a planning decision only; execution, candidate acceptance, integration and publication require separate authorization.

Optional host-dependent improvements: native activation, containment, durable storage adapters and concurrent provider integration when supported use cases require them. Not first-release prerequisites. See [Proportional governance](docs/GOVERNANCE.md).
