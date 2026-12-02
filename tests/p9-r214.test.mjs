// Independent structural checks; not behavioral or host activation evidence.
// Run: node --test tests/p9-r214.test.mjs
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const sources=['skills/test-driven-development/SKILL.md','skills/test-driven-development/writing-good-tests.md'].map(path=>readFileSync(new URL('../'+path,import.meta.url),'utf8'));
const checks=[
  [
    "S01",
    "non-functional|documentation-only",
    0
  ],
  [
    "S02",
    "already satisfies|already meets",
    0
  ],
  [
    "S03",
    "same (?:test|assertions)",
    0
  ],
  [
    "S04",
    "mandatory.*(?:CI|gates)",
    0
  ],
  [
    "S05",
    "never delete existing code",
    0
  ],
  [
    "S06",
    "not claiming a red-green cycle",
    0
  ],
  [
    "S07",
    "change detectors|private implementation",
    1
  ],
  [
    "S08",
    "framework.*(?:contract|mechanics)",
    1
  ],
  [
    "S09",
    "side effects.*before|before.*side effects",
    1
  ],
  [
    "S10",
    "mock.*(?:shape|structure)",
    1
  ],
  [
    "S11",
    "mutation.*(?:when|if).*tool",
    1
  ],
  [
    "S12",
    "```",
    1
  ],
  [
    "S13",
    "ship.*tests|tests.*ship",
    1
  ],
  [
    "S14",
    "consumer.*behavior",
    1
  ],
  [
    "S15",
    "no unauthorized",
    1
  ],
  [
    "S16",
    "systematic-debugging",
    0
  ],
  [
    "S17",
    "bounded wait.*(?:timeout|deadline)",
    1
  ],
  [
    "S18",
    "(?:reject|rejection).*?(?:early completion|completes before|early settlement)",
    1
  ],
  [
    "S19",
    "(?:finally|teardown).*?(?:release|cancel|clean)",
    1
  ],
  [
    "S20",
    "(?:preserve|surface).*?(?:original|primary) failure",
    1
  ]
];
for(const [id,pattern,index] of checks) test(id,()=>assert.match(sources[index],new RegExp(pattern,'i')));
