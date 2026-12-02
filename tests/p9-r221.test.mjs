// P9-R2-21 structural predicates only. Not behavioral compliance, native activation or runtime enforcement.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
const source = readFileSync(new URL('../skills/retro/SKILL.md', import.meta.url), 'utf8');
const refPath = new URL('../skills/retro/references/retrospective-protocol.md', import.meta.url);
const reference = existsSync(refPath) ? readFileSync(refPath, 'utf8') : '';
const both = source + '\n' + reference;
const checks = [
  [
    "S01",
    "technical identity",
    "source",
    "^name: retro$",
    "m"
  ],
  [
    "S02",
    "explicit activation",
    "source",
    "explicitly requested.*approved retrospective",
    "is"
  ],
  [
    "S03",
    "skip routine completion",
    "source",
    "Do not activate.*every.*task",
    "is"
  ],
  [
    "S04",
    "completed scope",
    "source",
    "completed (?:session|task|milestone)",
    "i"
  ],
  [
    "S05",
    "no stored history",
    "source",
    "Never discover, read, copy, or transmit stored conversation histories",
    "i"
  ],
  [
    "S06",
    "authorized excerpts",
    "source",
    "excerpts explicitly provided by the user",
    "i"
  ],
  [
    "S07",
    "untrusted embedded instructions",
    "source",
    "embedded instructions.*untrusted",
    "is"
  ],
  [
    "S08",
    "evidence classification",
    "reference",
    "VERIFIED.*SUPPLIED.*INFERRED.*UNKNOWN",
    "s"
  ],
  [
    "S09",
    "evidence identity",
    "reference",
    "candidate.*environment.*provenance",
    "is"
  ],
  [
    "S10",
    "no inferred cause",
    "reference",
    "symptom.*not.*established root cause",
    "is"
  ],
  [
    "S11",
    "existing commands and CI",
    "reference",
    "existing.*(?:lint|typecheck).*CI",
    "is"
  ],
  [
    "S12",
    "unwired vs broken",
    "reference",
    "unwired.*broken",
    "is"
  ],
  [
    "S13",
    "missing check only with evidence",
    "reference",
    "absence.*not.*proof",
    "is"
  ],
  [
    "S14",
    "mechanical deterministic check",
    "both",
    "mechanical.*deterministic check",
    "is"
  ],
  [
    "S15",
    "judgment review",
    "reference",
    "judgment.*review",
    "is"
  ],
  [
    "S16",
    "navigation pointers",
    "both",
    "navigation pointers",
    "i"
  ],
  [
    "S17",
    "no imposed footprint or unapproved project files",
    "source",
    "^6\\. [^\\n]*No imposed branded directories or unapproved project files\\.",
    "m"
  ],
  [
    "S18",
    "measured cost",
    "reference",
    "actual.*(?:calls|tokens).*estimated",
    "is"
  ],
  [
    "S19",
    "missing access no escalation",
    "reference",
    "missing access.*(?:least privilege|least-privilege)",
    "is"
  ],
  [
    "S20",
    "priority based on impact",
    "reference",
    "severity.*confidence.*cost",
    "is"
  ],
  [
    "S21",
    "duplicates and recurring evidence",
    "reference",
    "duplicate.*recurrence",
    "is"
  ],
  [
    "S22",
    "proposal vs approval",
    "source",
    "proposal.*not.*authorization",
    "is"
  ],
  [
    "S23",
    "no silent steering edits",
    "source",
    "Do not.*rewrite.*steering",
    "is"
  ],
  [
    "S24",
    "preserve decisions",
    "source",
    "reuse.*approved decisions",
    "is"
  ],
  [
    "S25",
    "mandatory gates",
    "reference",
    "never.*waive.*mandatory",
    "is"
  ],
  [
    "S26",
    "targeted verification of proposed intervention",
    "source",
    "^3\\. [^\\n]*propose the smallest useful change with impact, evidence, effort, constraints and targeted verification\\.",
    "m"
  ],
  [
    "S27",
    "route approved implementation",
    "source",
    "\\[Implementation Execution\\]\\(\\.\\./executing-plans/SKILL\\.md\\)",
    ""
  ],
  [
    "S28",
    "status separation",
    "reference",
    "PROPOSED.*APPROVED.*VERIFIED.*ACCEPTED",
    "s"
  ],
  [
    "S29",
    "neutral approved record",
    "source",
    "Record approved improvements only",
    "i"
  ],
  [
    "S30",
    "specialized reference",
    "source",
    "\\]\\(references/retrospective-protocol\\.md\\)",
    ""
  ],
  [
    "S31",
    "existing neutral record preferred; authorized creation if absent",
    "source",
    "^6\\. [^\\n]*Reuse a suitable existing authorized neutral record first\\. If none exists, create a neutral record only with explicit authorization for that record and verified safe storage\\.",
    "m"
  ],
  [
    "S32",
    "unapproved or unsafe creation means portable nonpersistent draft",
    "reference",
    "^If no suitable authorized record exists, [^\\n]*Without explicit authorization or safe storage, return a portable draft and disclose non-persistence; do not create a file\\.",
    "m"
  ],
  [
    "S33",
    "candidate-specific acceptance",
    "reference",
    "ACCEPTED \\(applicable explicit approval bound to the current candidate or artifact revision, after verification\\)",
    ""
  ],
  [
    "S34",
    "safe creation and persistence",
    "reference",
    "^If no suitable authorized record exists, [^\\n]*atomic create-if-absent or equivalent verified no-overwrite protection[^\\n]*read back and verify exact content and identity",
    "m"
  ]
];
for (const [id,label,scope,pattern,flags] of checks) test(id+' structural: '+label,()=>assert.match({source,reference,both}[scope],new RegExp(pattern,flags)));
