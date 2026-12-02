// Structural contract checks only; not behavioral review or host activation evidence.
// Run: node --test tests/p9-r215.test.mjs
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const sources=['skills/requesting-code-review/SKILL.md','skills/requesting-code-review/code-reviewer.md'].map(path=>readFileSync(new URL('../'+path,import.meta.url),'utf8'));
const checks=[
  [
    "S01",
    0,
    "material.*risk|risk.*material"
  ],
  [
    "S02",
    0,
    "mandatory.*independent review"
  ],
  [
    "S03",
    0,
    "self-review.*(?:cannot|must not|does not).*(?:substitute|satisfy|replace)"
  ],
  [
    "S04",
    0,
    "staged.*unstaged.*untracked"
  ],
  [
    "S05",
    0,
    "(?:fingerprint|digest).*snapshot|snapshot.*(?:fingerprint|digest)"
  ],
  [
    "S06",
    0,
    "(?:recheck|reconcile).*before.*(?:dispatch|sharing)"
  ],
  [
    "S07",
    0,
    "(?:draft|read-only).*PR|PR.*(?:read-only|draft)"
  ],
  [
    "S08",
    0,
    "(?:comment|submit).*explicit.*authoriz"
  ],
  [
    "S09",
    0,
    "(?:redact|redaction).*before.*(?:sharing|dispatch)"
  ],
  [
    "S10",
    0,
    "(?:reuse|consume).*existing.*review"
  ],
  [
    "S11",
    0,
    "(?:re-review|rereview).*affected"
  ],
  [
    "S12",
    1,
    "Critical.*High.*Medium.*Low.*Informational"
  ],
  [
    "S13",
    1,
    "(?:file:line|file and line).*evidence"
  ],
  [
    "S14",
    1,
    "(?:declined to judge|set aside).*reason"
  ],
  [
    "S15",
    1,
    "(?:reasonable|implicit).*expectation"
  ],
  [
    "S16",
    1,
    "(?:plan|requirement).*defect"
  ],
  [
    "S17",
    1,
    "(?:unverified|unknown).*coverage|coverage.*(?:unverified|unknown)"
  ],
  [
    "S18",
    1,
    "no.*nested delegation"
  ],
  [
    "S19",
    1,
    "(?:working tree|worktree).*index.*HEAD"
  ],
  [
    "S20",
    1,
    "READY.*NEEDS FIXES.*BLOCKED"
  ],
  [
    "S21",
    0,
    "(?:no|never).*branded"
  ],
  [
    "S22",
    0,
    "(?:no|not).*merge approval|does not authorize merge"
  ],
  [
    "S23",
    1,
    "(?:test counts|exit codes).*alone"
  ],
  [
    "S24",
    1,
    "(?:migration|rollback).*compatibility|compatibility.*(?:migration|rollback)"
  ],
  [
    "S25",
    1,
    "(?:strengths|Strengths).*specific"
  ],
  [
    "S26",
    0,
    "(?:unavailable|blocked).*mandatory|mandatory.*(?:unavailable|blocked)"
  ]
];
for (const [id,index,pattern] of checks) test(id,()=>assert.match(sources[index],new RegExp(pattern,'i')));
