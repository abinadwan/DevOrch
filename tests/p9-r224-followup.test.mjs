import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {integrationDecision} from '../skills/development-orchestration/references/integration-guard.mjs';
import {privacyDecision} from '../skills/development-orchestration/references/privacy-guard.mjs';

// Test-only contract composition, not a production dispatcher, authorization or provider proof.
function runCases({gates,skill,integrations,security,specialist,integrationDecision,privacyDecision}){
 const cases=[];
 const add=(id,actual,expected)=>cases.push({id,actual,expected});
 const expectedPolicy={ruleOrder:"array-order",selection:"first-match",conditionMatch:"all-strict-equality",fallback:"defaultDecision-if-no-match"};
 add("P01-policy-declaration",gates.matchPolicy??null,expectedPolicy);
 const matched=x=>gates.rules.filter(r=>Object.entries(r.when).every(([k,v])=>x[k]===v));
 const decide=x=>matched(x)[0]?.decision??gates.defaultDecision;
 const release={phase:"approve",event:"release",operation:"release",testResult:"pass",evidenceCurrent:true,approvalMatchesCandidate:true,operationAuthorized:true,requiredChecksPassed:true,checkpointVerified:true,releaseGatesPassed:true};
 const merge={...release,event:"merge",operation:"merge",targetRevisionVerified:true,integrationGatesPassed:true};
 const overlaps=[
  ["P02-release",release,["G04","G05"],"eligible-for-operation-preflight"],
  ["P03-merge",merge,["G04M","G05M"],"eligible-for-operation-preflight"],
  ["P04-resume",{event:"resume",checkpointVerified:true,recoveryDecision:"resume"},["G02","G03"],"resume-next-incomplete"],
  ["P05-design",{phase:"test",event:"result",testResult:"fail",failureCause:"design"},["G08","G10","G12"],"design"],
  ["P06-build",{phase:"test",event:"result",testResult:"fail",failureCause:"implementation"},["G09","G10","G12"],"build"],
  ["P07-approve",{phase:"test",event:"result",testResult:"pass",evidenceCurrent:true,checkpointVerified:true,requiredChecksPassed:true},["G11","G12"],"approve"]
 ];
 for(const [id,input,ids,decision] of overlaps)add(id,{ids:matched(input).map(r=>r.id),decision:decide(input)},{ids,decision});
 add("P08-default",decide({event:"not-defined"}),"stay");
 add("P09-strict-equality",decide({...release,checkpointVerified:"true"}),"block-release");
 add("P10-missing-field",decide({...release,requiredChecksPassed:undefined}),"block-release");
 add("P11-unknown-failure",decide({phase:"test",event:"result",testResult:"fail",failureCause:"unclassified"}),"analyze");
 add("T01-order-prose",skill.includes("first matching rule in array order")&&skill.includes("all when fields by strict equality")&&skill.includes("defaultDecision only if no rule matches"),true);
 add("T02-partial-integration-prose",integrations.includes("supported operations are read, checkpoint, merge, delete, handoff and release")&&integrations.includes("unsupported draft/ready operation")&&integrations.includes("not a veto")&&integrations.includes("release allow is not a substitute for the phase gate, verified checkpoint or current evidence"),true);
 add("T03-partial-distribution-prose",security.includes("distribution allow means only the rights, exclusions, notices and archive subcheck passed")&&security.includes("does not check runtimeVerified")&&security.includes("separate privacy, security, runtime and release authorization gates"),true);
 const ri={repo:"owner/example",branch:"feature/task",candidate:"abc",observedHead:"abc",capabilities:["read","release"],authorized:true,operation:"release",target:"v1.0",verifiedCandidate:"abc",requiredChecksPassed:true,releaseGatesPassed:true,approval:{operation:"release",repo:"owner/example",candidate:"abc",target:"v1.0"}};
 const pi={operation:"distribution",authorized:true,rightsVerified:true,exclusionsVerified:true,noticesVerified:true,archiveVerified:true,runtimeVerified:true};
 // The result is only the conjunction of synthetic observations, never execution permission.
 const composed=(g,i,p,host)=>({phase:decide(g),integration:integrationDecision(i),rights:privacyDecision(p),status:decide(g)==="eligible-for-operation-preflight"&&integrationDecision(i)==="allow"&&privacyDecision(p)==="allow"&&["runtimeVerified","privacyVerified","securityVerified","authorityVerified","providerVerified"].every(k=>host[k]===true)&&p.runtimeVerified===true?"preflight-only":"blocked"});
 const host={runtimeVerified:true,privacyVerified:true,securityVerified:true,authorityVerified:true,providerVerified:true};
 const allowed={phase:"eligible-for-operation-preflight",integration:"allow",rights:"allow",status:"preflight-only"};
 add("C01-release-all-synthetic",composed(release,ri,pi,host),allowed);
 add("C02-runtime-false",composed(release,ri,{...pi,runtimeVerified:false},{...host,runtimeVerified:false}),{...allowed,status:"blocked"});
 add("C03-runtime-unknown",composed(release,ri,{...pi,runtimeVerified:undefined},{...host,runtimeVerified:undefined}),{...allowed,status:"blocked"});
 add("C04-checkpoint-false",composed({...release,checkpointVerified:false},ri,pi,host),{...allowed,phase:"block-release",status:"blocked"});
 add("C05-checkpoint-unknown",composed({...release,checkpointVerified:undefined},ri,pi,host),{...allowed,phase:"block-release",status:"blocked"});
 add("C06-rights-unknown",composed(release,ri,{...pi,rightsVerified:undefined},host),{...allowed,rights:"blocked-rights",status:"blocked"});
 add("C07-privacy-unknown",composed(release,ri,pi,{...host,privacyVerified:undefined}),{...allowed,status:"blocked"});
 add("C08-release-authority-absent",composed({...release,operationAuthorized:false},{...ri,authorized:false},pi,{...host,authorityVerified:false}),{...allowed,phase:"block-release",integration:"blocked-approval",status:"blocked"});
 add("C09-provider-unknown",composed(release,ri,pi,{...host,providerVerified:undefined}),{...allowed,status:"blocked"});
 // Draft creation is a specialist path. Merge-only failure does not grant or deny draft authority.
 const draft=(draftAuthorized,creationGates,priorReconciled,mergeOnlyPassed)=>({generic:integrationDecision({...ri,operation:"draft"}),specialistContract:specialist.includes("A check that applies only to merge may be FAIL, UNKNOWN, BLOCKED or not yet run without blocking draft creation."),draft:draftAuthorized===true&&creationGates===true&&priorReconciled===true?"draft-preflight-only":"blocked",merge:mergeOnlyPassed===true?"merge-preflight-separate":"blocked"});
 add("C10-valid-draft-merge-fail",draft(true,true,true,false),{generic:"reconcile",specialistContract:true,draft:"draft-preflight-only",merge:"blocked"});
 add("C11-draft-auth-missing",draft(false,true,true,false),{generic:"reconcile",specialistContract:true,draft:"blocked",merge:"blocked"});
 add("C12-draft-creation-gate-missing",draft(true,undefined,true,false),{generic:"reconcile",specialistContract:true,draft:"blocked",merge:"blocked"});
 add("C13-draft-prior-unknown",draft(true,true,undefined,false),{generic:"reconcile",specialistContract:true,draft:"blocked",merge:"blocked"});
 // Package-only preflight: unused host runtime does not constitute a claimed capability.
 const packagePreflight=(g,i,p,h)=>decide(g)==="eligible-for-operation-preflight"&&integrationDecision(i)==="allow"&&privacyDecision(p)==="allow"&&["privacyVerified","securityVerified","authorityVerified","providerVerified"].every(k=>h[k]===true)&&(h.runtimeClaimed===false||h.runtimeClaimed===true&&h.runtimeVerified===true)?"preflight-only":"blocked";
 add("PG01-package-no-host-runtime",packagePreflight(release,ri,{...pi,runtimeVerified:false},{...host,runtimeClaimed:false,runtimeVerified:false}),"preflight-only");
 add("PG02-claimed-runtime-unknown",packagePreflight(release,ri,pi,{...host,runtimeClaimed:true,runtimeVerified:undefined}),"blocked");
 add("PG03-package-rights-unknown",packagePreflight(release,ri,{...pi,rightsVerified:undefined},{...host,runtimeClaimed:false}),"blocked");
 add("PG04-package-privacy-unknown",packagePreflight(release,ri,pi,{...host,runtimeClaimed:false,privacyVerified:undefined}),"blocked");
 add("PG05-record-contract",gates.observationContract?.checkpointVerified.includes("in-session")===true,true);
 add("PG06-guard-boundary",gates.observationContract?.integrationGatesPassed.includes("never bypass")===true,true);
 return cases;
}

const read=p=>readFileSync(new URL(p,import.meta.url),'utf8');
const root='../skills/development-orchestration/';
const results=runCases({gates:JSON.parse(read(root+'references/gates.json')),skill:read(root+'SKILL.md'),integrations:read(root+'references/integrations.md'),security:read(root+'references/security-localization.md'),specialist:read('../skills/finishing-a-development-branch/references/branch-integration.md'),integrationDecision,privacyDecision});
let failed=0;
for(const c of results){try{assert.deepEqual(c.actual,c.expected,c.id);console.log('PASS '+c.id);}catch(e){failed++;console.error('FAIL '+c.id+': '+e.message);}}
console.log((results.length-failed)+'/'+results.length+' R224 follow-up cases passed');
if(failed)process.exitCode=1;
