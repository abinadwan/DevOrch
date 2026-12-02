import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {integrationDecision} from '../skills/development-orchestration/references/integration-guard.mjs';
const cases=JSON.parse(readFileSync(new URL('./fixtures/p6-integration-scenarios.json',import.meta.url),'utf8'));
for(const x of cases)assert.equal(integrationDecision(x.input),x.expected,x.id);
console.log(`${cases.length}/${cases.length} integration cases passed`);
