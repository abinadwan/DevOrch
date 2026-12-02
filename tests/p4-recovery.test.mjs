import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {decideResume,decideWrite,verifyReadback} from '../skills/development-orchestration/references/recovery.mjs';
const cases=JSON.parse(readFileSync(new URL('./fixtures/p4-recovery-scenarios.json',import.meta.url),'utf8'));
for(const x of cases){
 const actual=x.op==='resume'?decideResume(x.input):x.op==='write'?decideWrite(x.input):verifyReadback(x.input.expected,x.input.actual);
 assert.deepEqual(actual,x.expected,x.id);
}
console.log(`${cases.length}/${cases.length} recovery cases passed`);
