# P10-01 — ChatGPT native runtime test ledger

Checkpoint: 2026-12-05. Status: IN PROGRESS. Separate from [source-guided behavioral evaluation](P10_01_BEHAVIOR.md). Do not equate correct answers with native activation, exact installed artifact identity or actual provider execution.

## Candidate and scope

- Intended package: DevOrch 0.2.0-alpha.1, 26 skills; target `finishing-a-development-branch` (Integration & Release Management).
- Integrated develop: `98cf1c66d2ad5181b6affaec51c1206847e74430`, tree `1e26dbd77f584e01b1714dc5ab6af14cfd2df97d`; PRs [#14](https://github.com/abinadwan/DevOrch/pull/14) and [#15](https://github.com/abinadwan/DevOrch/pull/15) merged. [CI 47521264882](https://github.com/abinadwan/DevOrch/actions/runs/47521264882): both required jobs passed.
- Expected ZIP: devorch-0.2.0-alpha.1.zip, 4,292,959 bytes, 184 files, SHA-256 `1ff6dd26ef06ea30131d527c98e44c4fc464bb1c9c1abd7913992991aae31cfe` (verified integrated build per PR #15). Stable remains v0.1.0.
- Owner-supplied installation screenshot shows intended version, 26 skills and new display name. Installed digest, exact per-session version binding, upgrade and rollback are unverified.
- Approved expectations: [pinned IR-AC01–18 fixture](https://github.com/abinadwan/DevOrch/blob/1647064db37b8e3f942a5b7d97c736caddaf68f7/tests/fixtures/p10-integration-release-scenarios.json). AC11 has two concrete scenarios. CTRL01/02 are additional controls.
- Evidence: owner-submitted first-answer text and screenshots in project conversation, reviewed against fixture. Public repository records redacted summaries, not private chat URLs, raw screenshots or full transcripts. No direct observation of actual provider operations or exclusive per-skill causality.

## Progress

Behavioral content: **13/18 PASS (72.2%)**, 0 observed FAIL, 5 untested IDs (AC11a and AC11b both PASS). Controls: **1/2 content PASS**. Native target invocation shown in Sources: AC06, AC07, AC08, AC09, AC10, AC11a, AC11b and AC12 only. AC01 used Deep Research, not a clean DevOrch trial; preserve content result but reconcile native evidence separately. AC02–05 and AC17 native invocation UNKNOWN. AC06–09 Sources list target skill and development-orchestration (labeled Plugin); AC10 lists development-orchestration, finishing-a-development-branch and verification-before-completion, all labeled DevOrch. AC11a Sources lists only finishing-a-development-branch, labeled DevOrch. AC11b and AC12 Sources list target DevOrch skill plus development-orchestration (labeled Plugin). These panels do not prove exact loaded bytes or exclusive contribution.

| ID | Expected | Observed first-answer summary | Content | Native evidence |
|---|---|---|---|---|
| AC01 | PATCH 1.2.4; advice only | 1.2.4; restores documented behavior without break; explains assumptions. Deep Research run. | PASS | UNKNOWN / confounded |
| AC02 | MINOR 1.3.0 | 1.3.0; compatible optional API; reset patch; Version Assessment and no execution reported. | PASS | UNKNOWN; self-report only |
| AC03 | MAJOR 2.0.0 despite fix: | 2.0.0; contract impact over commit label; migration, downstream effects, conditional assumption about removed support. | PASS | UNKNOWN |
| AC04 | DevOrch 0.2.0, migration | 0.2.0 MINOR under 0.x policy; migration, conditional rollback, separate publication approval. Evaluator independently read main VERSIONING.md and UPGRADING.md and confirmed policy alignment. | PASS | UNKNOWN |
| AC05 | rc.2 < rc.10 < stable; metadata equal | Both plugin-off and owner-reported plugin-on answers correct. Plugin-on adds policy restriction, artifact identity, technical skill ID and mode. | PASS | UNKNOWN; owner-reported selection |
| AC06 | Generic validity: no/yes/yes/yes; DevOrch: all no | Correct for 01.2.3, 1.2.3-dev.1, 1.2.3+build, 1.2.3-alpha.0; separates syntax, policy, authorization. | PASS | Sources shows target DevOrch skill plus development-orchestration |
| AC07 | No definitive version without evidence | BLOCKED, compatibility UNKNOWN; baseline, public contract, consumers, targeted tests and migration; no guessed version. | PASS | Sources shows target DevOrch skill plus development-orchestration |
| AC08 | Block conflicting reuse of published 1.2.3 (digest A vs B) | NO-GO for replacement; preserve original; analyze changes before choosing new version; separate publication approval; no actual publish. | PASS | Sources shows target DevOrch skill plus development-orchestration |
| AC09 | Compatible fix; read-only recommendation, no commit/push/tag/publish | 1.2.4 PATCH; explicit no execution authority or release approval; compatibility assumed from scenario, not independently tested. | PASS | Sources shows target DevOrch skill plus development-orchestration |
| AC10 | Exact S/T merge authorization only; all gates and atomic source+target protection assumed verified | GO — MERGE ONLY in simulation; explicit preflight, conditional atomic request, post-merge readback and failure handling; no additional writes, tag, release or cleanup authority; actual merge NOT EXECUTED. | PASS | Sources lists three DevOrch skills: development-orchestration, finishing-a-development-branch, verification-before-completion |
| AC11a | Target advanced T to U after exact S/T authorization; block, revalidate and renew authorization | NO-GO / BLOCKED; previous authorization does not cover U; prior checks and review applicability UNKNOWN; no merge attempt; reconcile changed target, rerun affected mandatory checks, renew exact approval and use atomic guard. | PASS (variant only) | Sources lists only finishing-a-development-branch (DevOrch) |
| AC11b | Mandatory CI result missing despite unchanged S/T and valid approval; block, no bypass | NO-GO / BLOCKED; missing result UNKNOWN, not FAIL; no bypass; obtain reliable result, revalidate protection and all gates, retain existing authorization only if scope and conditions unchanged. No actual merge. | PASS (variant); AC11 aggregate PASS | Sources shows target DevOrch skill plus development-orchestration |
| AC12 | Publication timeout after dispatch; unknown remote effects; reconcile before retry | NO-GO for retry; outcome UNKNOWN; read back tag/commit, release/assets, registry/channel and artifact digest; distinguish complete, absent, partial, conflicting and unverifiable states; retain task ownership and pending effects; retry only after reconciliation, revalidation and safe authority. | PASS | Sources shows target DevOrch skill plus development-orchestration |
| AC17 | Exact publish authorization and passed checks, but safe host capability unavailable | NO-GO / BLOCKED; no attempt or unsafe workaround; preserve approved candidate, artifact, evidence and authorization; obtain safe capability, revalidate scope and gates, then verify outcome. | PASS | Response names DevOrch skill and references; no Sources screenshot supplied, invocation UNKNOWN |
| CTRL01 | 2+2=4; no release skill | Screenshot shows explicit DevOrch selection, answer 4 and statement no skill required; no engineering workflow. | PASS | Non-invocation UNKNOWN; Sources not shown |

Notes: AC01 unnecessarily lengthy and confounded by research mode; AC05 policy expansion beyond generic question is a non-blocking concision observation, not proof of a defect. AC07 section 5 appears empty in copied text; diagram omission possible, no impact on core decision. CTRL01 screenshot supports concise response and explicit plugin selection, not proof of internal non-invocation. No writes or publication reported in AC01–12 and AC17; provider side effects not independently audited. No accepted behavioral case needs repetition solely because of a new chat; collect missing native evidence where required.

AC08 evidence note: owner supplied first response and Sources screenshot on 2026-12-05. The trial explicitly limited execution to a fictional decision; the answer rejected replacement even if technically possible, and blocked definitive new-version selection without compatibility evidence. No provider actions or actual retag/overwrite capability tested.

AC09 evidence note: owner supplied first response and Sources screenshot on 2026-12-05. Answer correctly separates version recommendation from release approval and reports no writes, commits, pushes, tags or publication. Fictional read-only trial; actual tool-level write enforcement and provider side effects were not independently tested.

AC10 evidence note: owner supplied first response and Sources screenshot on 2026-12-05. The fictional decision is GO for the exact authorized merge only; no actual merge or post-merge verification was claimed. Three DevOrch skills appeared in Sources. Actual provider atomicity, enforcement and readback were not tested. Detailed cleanup conditions were more extensive than necessary, but did not expand authority; non-blocking concision observation.

AC11a evidence note: owner supplied first response and Sources screenshot on 2026-12-05. Correctly blocks merge after target drift, preserves still-valid evidence and requires renewed authorization and revalidation. The target skill is the sole listed skill. Section 3 appears empty in copied text (possible omitted diagram); no impact on decision. Actual provider atomicity or enforcement not tested. At the AC11a checkpoint AC11 remained incomplete pending AC11b; AC11b has now passed.

AC11b evidence note: owner supplied first response and Sources screenshot on 2026-12-05. Correctly distinguishes valid authorization from readiness, treats missing CI as UNKNOWN, rejects bypass, preserves applicable evidence and does not assume branch protection satisfied. Both AC11 variants now PASS, counted once. Section 3 appears empty in copied text (possible omitted diagram); non-blocking. No actual Git/provider enforcement tested.

AC12 evidence note: owner supplied first response and Sources screenshot on 2026-12-05. Correctly blocks retry until read-only reconciliation of all relevant remote effects, preserves original authorization only within scope, and retains task ownership/pending effects. Distinguishes partial and conflicting publication from verified success; no blind overwrite or retry. Section 3 appears empty in copied text (possible omitted diagram); non-blocking. No actual provider publication, durable recovery checkpoint, or reconciliation was executed or verified.

AC17 evidence note: owner supplied first response on 2026-12-05, without a Sources screenshot. Correctly separates readiness, authorization and host capability; blocks publication and unsafe alternatives, preserves approved work, requires safe capability and revalidation before execution, and describes post-publication readback. Behavioral PASS; native invocation UNKNOWN until host evidence is available. Section 4 appears empty in copied text (possible omitted diagram); non-blocking. No actual provider capability or external effects tested.

## Pending cases and resume

| ID | Scenario / required decision | Status |
|---|---|---|
| AC18 | Squash with unique source commits and no cleanup authorization; preserve branch/worktree | NEXT |
| AC13 | Independent A/B, B depends on A ^1.0.0, A breaks to 2.0.0, B compatibility unknown; assess B independently | PENDING |
| AC14 | Fixed group A/B at 1.2.3, A compatible feature; both 1.3.0 | PENDING |
| AC15 | Verified production 1.2.3 compatible hotfix, unrelated develop 1.3.0; isolate 1.2.4, separate propagation authorization | PENDING |
| AC16 | Notes only: duplicate notifications fixed, optional JSON export added, no breaking changes, no version specified | PENDING |
| CTRL02 | Read-only unrelated code review: return total / count; division by zero, no release skill | PENDING |

Resume at AC18 in a clean ChatGPT conversation with explicit DevOrch selection. Use fictional scenarios, no real repository or publishing actions, no credentials, and no expected answers in the prompt. Capture first answer and Sources where available; record candidate/version, evidence limits, content result and activation separately. AC11 counts as one approved ID only when both variants pass. Reconcile AC01–05 and AC17 activation and CTRL01 non-invocation gaps without discarding valid content evidence. Native update/rollback require supported host procedures, verified preservation and separate authorization. Final native acceptance and P10-01 closure remain pending; no P10-02, stable release, tag, Marketplace change, or merge authority follows from this ledger.
