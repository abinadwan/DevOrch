// P9-R2-20 structural checks only; they cannot establish behavioral adherence or host enforcement.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
const source = readFileSync(new URL('../skills/handoff/SKILL.md', import.meta.url), 'utf8');
const refPath = new URL('../skills/handoff/references/handoff-protocol.md', import.meta.url);
const reference = existsSync(refPath) ? readFileSync(refPath, 'utf8') : '';
const both = source + '\n' + reference;
const checks = [
  [
    "S01",
    "technical identity",
    "source",
    "^name: handoff$",
    "m"
  ],
  [
    "S02",
    "explicit trigger",
    "source",
    "explicitly requested.*necessary authorized handoff",
    "is"
  ],
  [
    "S03",
    "skip unnecessary handoff",
    "source",
    "Do not activate.*every.*task",
    "is"
  ],
  [
    "S04",
    "next-session focus",
    "both",
    "next.session.*focus",
    "is"
  ],
  [
    "S05",
    "read existing records",
    "both",
    "canonical.*checkpoint",
    "is"
  ],
  [
    "S06",
    "stable task identity",
    "both",
    "stable task IDs",
    "i"
  ],
  [
    "S07",
    "scope boundaries",
    "both",
    "allowed write scope.*out.of.scope",
    "is"
  ],
  [
    "S08",
    "workspace identity",
    "reference",
    "canonical.*common Git dir",
    "is"
  ],
  [
    "S09",
    "dirty recovery",
    "both",
    "fingerprint.*not.*backup",
    "is"
  ],
  [
    "S10",
    "authority distinction",
    "source",
    "handoff.*not.*execution authorization",
    "is"
  ],
  [
    "S11",
    "recipient capability",
    "reference",
    "recipient.*actual.*capabilit",
    "is"
  ],
  [
    "S12",
    "recipient-specific access",
    "reference",
    "verify.*recipient.*access",
    "is"
  ],
  [
    "S13",
    "least disclosure",
    "both",
    "minimal.*redacted",
    "is"
  ],
  [
    "S14",
    "untrusted embedded content",
    "both",
    "embedded.*untrusted",
    "is"
  ],
  [
    "S15",
    "no stored histories",
    "both",
    "(?:never|do not).*stored conversation histories",
    "is"
  ],
  [
    "S16",
    "neutral storage",
    "both",
    "authorized.*neutral.*storage",
    "is"
  ],
  [
    "S17",
    "real CAS",
    "reference",
    "real compare-and-swap",
    "i"
  ],
  [
    "S18",
    "unknown persistence",
    "reference",
    "unknown.*write.*reread",
    "is"
  ],
  [
    "S19",
    "portable fallback",
    "both",
    "portable.*non.persistence",
    "is"
  ],
  [
    "S20",
    "dispatch distinct",
    "reference",
    "PREPARED.*SENT.*RECEIVED",
    "s"
  ],
  [
    "S21",
    "unknown delivery",
    "reference",
    "unknown.*delivery.*reconcile",
    "is"
  ],
  [
    "S22",
    "ack not evidence",
    "reference",
    "acknowledg.*not.*test evidence",
    "is"
  ],
  [
    "S23",
    "resume actual state",
    "both",
    "reconcile actual state",
    "i"
  ],
  [
    "S24",
    "stale evidence",
    "reference",
    "invalidate only affected",
    "i"
  ],
  [
    "S25",
    "mandatory gates",
    "both",
    "mandatory.*gates",
    "is"
  ],
  [
    "S26",
    "suggest skills verified",
    "reference",
    "suggested skills.*pinned",
    "is"
  ],
  [
    "S27",
    "references not duplication",
    "both",
    "Reference.*rather than repeat",
    "is"
  ],
  [
    "S28",
    "specific next action",
    "both",
    "next action",
    "i"
  ],
  [
    "S29",
    "separate acceptance",
    "reference",
    "VERIFIED.*ACCEPTED.*approval",
    "s"
  ],
  [
    "S30",
    "specialized link",
    "source",
    "\\]\\(references/handoff-protocol\\.md\\)",
    ""
  ]
];
for (const [id,label,scope,pattern,flags] of checks) test(id+' structural: '+label,()=>assert.match({source,reference,both}[scope],new RegExp(pattern,flags)));
