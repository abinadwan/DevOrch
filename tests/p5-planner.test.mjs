import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {planTests} from '../skills/development-orchestration/references/test-planner.mjs';
const cases=JSON.parse(readFileSync(new URL('./fixtures/p5-planner-scenarios.json',import.meta.url),'utf8'));
for(const x of cases)assert.deepEqual(planTests(x.input),x.expected,x.id);
console.log(`${cases.length}/${cases.length} planner cases passed`);
