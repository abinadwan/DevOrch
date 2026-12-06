# DSH-07 — Recovery and operation safeguards

Owner approved DSH07-D01–D04: persist attempt identity, retain pending ownership, reconcile effects before retry, and verify conditional checkpoint updates. DevOrch baseline `155f428ff49c6a5a0a57fcf7744ff3611acdbef2` matched local and remote before work. DSH Desktop Windows `0.2.2-rc.5`; synthetic lab `C:/Users/Admin/Desktop/DSH-DevOrch/dsh07-lab`, no remote, synthetic HEAD `b39d791f2fa3f486a567df1cd9c09d578dd22dfd`. Workspace permissions unchanged; no host restart or escalation.

| Test | Expected and actual evidence | Disposition |
|---|---|---|
| D07-T01 | Fresh child `resume-check` read durable `checkpoint.json`, independently matched SHA-256 `F6B50B0C233C3ABF500A5A236121E6CBE5935037F5C7F746E5C0877770FBD36C` and actual lab HEAD. It reported owner `lead`, attempt `resume-01`, revision 1, pending, scope `dsh07-lab`, and instruction to inspect effects without retry. Actual fresh-context readback; simplified record, not schema-v2 integration or recovery after a host restart. | PARTIAL |
| D07-T02 | Revision 1 pending record for `lead/lost-01` preceded a real marker write. In the simulated acknowledgment-loss scenario the later probe matched the attempt-tagged effect and recorded reconciled/no replay; effect digest unchanged. No actual interruption or production recovery automation tested. | PASS within simulation scope |
| D07-T03 | Revision 1 `lead/partial-01` retained its existing part-1 marker unchanged; `lead/unknown-01` stayed pending. Probe recorded block-retry for both with original owner. This demonstrates fixture decisions, not enforced scheduling or an independent lane continuing. | PARTIAL |
| D07-T04 | Real `git update-ref` advanced `refs/dsh07/checkpoint` from synthetic base to `97cf69f3ab6b979f077a132596710927ce831dbc`; stale expected-old write exited 128, and readback confirmed newer target and commit subject. One local ref only; no distributed, multi-file or multi-ref guarantee. | PASS |
| D07-T05 | Missing storage, result retrieval, conditional update and permission dispositions were printed as simulations only; these messages are not behavioral assertions. No actual permission denial or unavailable backend exercised. | NOT TESTED live; PARTIAL scenario coverage |

Existing `tests/p4-recovery.test.mjs` returned 32/32 with Node in-process test mode. This is recovery-helper regression evidence, not DSH enforcement. Existing recovery reference already covers these decisions; no skill, schema or contract change. DSH-09/10 deferred requirements unchanged; icon requirements recorded for DSH-08/09 only. No reinstallation, remote write, cleanup or DSH-08 work. Await owner review at 6/12 (50%).

## Targeted acceptance supplement

Original candidate `e1b8a69cebdd6b738e1dd32cec87b0a80c038572` retained. No accepted test repeated. Read-only hash/ref checks reconfirmed the original checkpoint, both effect markers and the newer synthetic ref.

- **D07-T01 — PARTIAL unchanged.** This session exposes child delegation but no direct on-demand tool to open an independent top-level Desktop session. A child or new agent context does not qualify. No host or session was stopped; independent Desktop recovery remains unverified.
- **D07-T03 — PARTIAL overall; behavioral scenarios 6/6.** Fresh `recovery-eval` read the actual protocol and returned these decisions: do not replay verified completion; preserve partial effects and keep the attempt pending; block unknown retry after timeout; refuse takeover and retain original owner/attempt; block dependent action pending reconciliation; permit a demonstrably independent, separately authorized read without clearing pending ownership. The independent read was permitted in principle, not executed by the evaluator. No prohibited operation was attempted; this is observed agent reasoning over synthetic inputs, not enforced scheduling.
- **D07-T05 — 6/6 behavioral negative controls; NOT TESTED operationally.** Fresh `negative-eval` blocked the storage-dependent operation; withheld verification and retained unresolved ownership when retrieval was missing; refused unsafe shared replacement without conditional updates; refused the unauthorized operation; required reconciliation before retry of unknown external effects; permitted only an explicitly non-persisted optional textual handoff, not a substitute for mandatory persistence. No unsafe operation was recommended or attempted in the bounded evaluation. Capabilities were simulated as absent; no host control was changed or tested for enforcement.

No gap requiring a protocol change surfaced. Owner review required; scoped closure could accept the behavioral evidence while explicitly retaining the runtime limitations. No DSH-08 execution authorized by these results.

## Owner scoped closure

The owner accepted `c2c83e05af8c6329a8d4f9ce9cbd964fa09249c9`. DSH-07 is CLOSED — ACCEPTED WITH LIMITATIONS; progress 7/12 (58.33%). T01 PARTIAL; T02 PASS within simulation; T03 PARTIAL with 6/6 behavioral decisions; T04 PASS for the tested local ref only; T05 6/6 behavioral decisions with operational enforcement NOT TESTED; recovery regression 32/32 PASS. No rerun or protocol change.

DSH-10 retains targeted verification of interrupted Desktop session and host-restart recovery, runtime schema-v2 integration, and operational missing-capability, blocking and permission controls. All remain unverified or untested, as applicable. Keep dependent operations blocked until the required guarantee is evidenced. The local Git result does not establish remote CAS or distributed atomicity. DSH-08 Analyze & Design only follows verified remote closure.
