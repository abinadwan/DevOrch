import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
const skill = readFileSync(new URL('../skills/verification-before-completion/SKILL.md', import.meta.url), 'utf8');
const ref = new URL('../skills/verification-before-completion/references/verification-evidence.md', import.meta.url);
const reference = existsSync(ref) ? readFileSync(ref, 'utf8') : '';
const source = skill + '\n' + reference;
const checks = [
  [
    "S01",
    "stable technical ID",
    "^name: verification-before-completion$"
  ],
  [
    "S02",
    "explicit/implied triggers",
    "explicit and implied completion"
  ],
  [
    "S03",
    "next dependent task",
    "moving to the next dependent task"
  ],
  [
    "S04",
    "claim mapping",
    "Map each claim to a check"
  ],
  [
    "S05",
    "reuse matching evidence",
    "Reuse only evidence"
  ],
  [
    "S06",
    "transitive invalidation",
    "transitive dependencies"
  ],
  [
    "S07",
    "no new turn reruns",
    "Never rerun solely because a new message began"
  ],
  [
    "S08",
    "provenance",
    "trusted command provenance"
  ],
  [
    "S09",
    "host controls",
    "actual host controls"
  ],
  [
    "S10",
    "complete output",
    "complete relevant output"
  ],
  [
    "S11",
    "counts",
    "executed/passed/failed/skipped counts"
  ],
  [
    "S12",
    "zero test guard",
    "zero executed tests"
  ],
  [
    "S13",
    "uncertain effects",
    "never replay uncertain side effects"
  ],
  [
    "S14",
    "statuses",
    "PASS, FAIL, SKIPPED, BLOCKED or UNKNOWN"
  ],
  [
    "S15",
    "mandatory gates",
    "do not silently waive mandatory checks"
  ],
  [
    "S16",
    "acceptance split",
    "ACCEPTED requires separate"
  ],
  [
    "S17",
    "safe RED",
    "Never revert, stash, discard or overwrite user work"
  ],
  [
    "S18",
    "same assertions",
    "same assertions on the candidate"
  ],
  [
    "S19",
    "delegated diff",
    "actual baseline-to-candidate diff"
  ],
  [
    "S20",
    "independent review",
    "self-review is not independent review"
  ],
  [
    "S21",
    "runner fallback",
    "least burdensome authorized capable executor"
  ],
  [
    "S22",
    "zero footprint",
    "no imposed files"
  ],
  [
    "S23",
    "no invented evidence",
    "Never fabricate commands run"
  ],
  [
    "S24",
    "targeted testing link",
    "references/targeted-testing.md"
  ],
  [
    "S25",
    "evidence reference link",
    "references/verification-evidence.md"
  ],
  [
    "S26",
    "record fields",
    "Evidence record"
  ],
  [
    "S27",
    "build artifact",
    "expected artifact or output exists"
  ],
  [
    "S28",
    "supplied report limitation",
    "not independently observed raw execution"
  ],
  [
    "S29",
    "not executed examples",
    "Illustrative decision cases \\(not executed\\)"
  ],
  [
    "S30",
    "candidate approval invalidation",
    "Candidate changes invalidate affected evidence and approvals"
  ]
];
for (const [id, label, pattern] of checks) test(id + ' ' + label, () => assert.match(source, new RegExp(pattern, 'im')));
