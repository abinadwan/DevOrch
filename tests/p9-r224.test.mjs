import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {integrationDecision} from '../skills/development-orchestration/references/integration-guard.mjs';
import {decideResume,decideWrite} from '../skills/development-orchestration/references/recovery.mjs';
import {planTests} from '../skills/development-orchestration/references/test-planner.mjs';
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const gates=read('../skills/development-orchestration/references/gates.json');
assert.deepEqual(gates.matchPolicy, {"ruleOrder":"array-order","selection":"first-match","conditionMatch":"all-strict-equality","fallback":"defaultDecision-if-no-match"});
const decideGate=x=>gates.rules.find(r=>Object.entries(r.when).every(([k,v])=>x[k]===v))?.decision??gates.defaultDecision;
const cases=read('./fixtures/p9-r224-scenarios.json');
const methods={integration:integrationDecision,resume:decideResume,write:decideWrite,gate:decideGate,planner:planTests};
let failed=0;
for(const c of cases){try{const actual=methods[c.kind](c.input);if(c.expected!==null&&typeof c.expected==='object'){for(const [k,v] of Object.entries(c.expected))assert.deepEqual(actual?.[k],v,c.id+': '+k);}else assert.deepEqual(actual,c.expected,c.id);console.log('PASS '+c.id);}catch(e){failed++;console.error('FAIL '+c.id+': '+e.message);}}
console.log((cases.length-failed)+'/'+cases.length+' R224 cases passed');
if(failed)process.exitCode=1;
