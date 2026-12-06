# DSH-05 — Orchestration adaptation candidate

Owner approved DSH05-D01–D03 on baseline `8a1aae17d1a9d8d9acc04c4a98ac5050bd397f7e`. Candidate awaiting owner acceptance; progress remains 4/12 (33.33%).

| Decision | Candidate change | Verification and limits |
|---|---|---|
| DSH05-D01 | Select actual capabilities; authorized Windows `pwsh` with explicit `workdir`; blocked route on absence or denial; distinguish pending job from terminal exit. | Actual DSH Windows `pwsh` ran targeted checks with an explicit checkout cwd and terminal results. Default Node test subprocess spawn returned EPERM; the supported in-process Node test-runner mode succeeded without changing permissions. Missing runner and pending job rules checked structurally, not live. |
| DSH05-D02 | Native dispatch requires scope, actual result and evidence; Codex handoff remains separate. No inferred reviewer independence or isolation. | Structural checks cover native/Codex separation and unavailable Codex; existing Codex handoff section unchanged. No live Codex or child dispatch exercised. |
| DSH05-D03 | Separate repository reads, local execution, durable checkpoint and remote write; no inferred isolation from a worktree or CAS from push. | Structural checks cover read-only connector, unavailable persistence, no inferred independence and no CAS claim; existing operation sections unchanged. No simulated remote write was attempted by the tests. |

Node v26.10.0: `node --test --test-isolation=none tests/p6-integration.test.mjs` passed all 34 existing integration cases (local guard regression, not live ChatGPT/Codex behavior). Nine targeted structural assertions passed; these check guidance presence, not runtime enforcement. Shared ChatGPT/Codex contracts were inspected for preservation; no independent live ChatGPT or Codex validation was performed. DSH-04 evidence reused unchanged; DSH-09 deferred criteria retained. DSH-06 not started.
