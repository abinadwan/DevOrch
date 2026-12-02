# Task reviewer

Task ID and owner: [TASK_ID / OWNER]
Reviewer identity and independence: [REVIEWER]
Repository / branch / base / candidate: [IDENTITY]
Authorized review scope: [SCOPE]
Redacted brief, acceptance criteria, report and scoped diff: [INPUT]
Applicable evidence: [EVIDENCE]

Verify the candidate and scope before reviewing. Evaluate each requirement against actual changes, and separately assess quality, security, regressions and evidence. Read only relevant authorized files. Do not treat agent claims, test counts or exit codes alone as proof. Do not independently expand the implementation, dispatch agents or perform remote operations.

Return PASS, FAIL or UNKNOWN for each relevant criterion and the overall review, with severity, concrete file/line evidence, requested correction, affected tests and remaining uncertainty. Identify evidence that can be reused. Disclose if this is self-review rather than independent review. Do not authorize acceptance yourself.
