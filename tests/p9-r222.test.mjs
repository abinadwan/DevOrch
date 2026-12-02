import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { resolve, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
const root=resolve(fileURLToPath(new URL('..', import.meta.url)));
const skillRoot=resolve(root,'skills/writing-skills');
function list(dir){return readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?list(resolve(dir,e.name)):[resolve(dir,e.name)]);}
const paths=list(resolve(root,'skills')).map(p=>relative(root,p).split('\\').join('/'));
const files=Object.fromEntries(['SKILL.md','references/discovery.md','references/evaluation.md','references/flowcharts.md'].map(p=>[p,existsSync(resolve(skillRoot,p))?readFileSync(resolve(skillRoot,p),'utf8'):'']));
const runtime=readFileSync(resolve(root,'tests/p9-runtime.test.py'),'utf8');
function exactApprovedSkillTree(paths) {
  const prefix="skills/writing-skills/";
  const expected=["SKILL.md","references/discovery.md","references/evaluation.md","references/flowcharts.md","agents/openai.yaml","assets/icon.svg","assets/icon.png"].map(x=>prefix+x).sort();
  const actual=paths.filter(x=>x.startsWith(prefix)).sort();
  return actual.length===expected.length&&actual.every((x,i)=>x===expected[i]);
}
function structural(files,paths,runtime) {
  const skill=files["SKILL.md"]||"", author=files["references/discovery.md"]||"", evaluation=files["references/evaluation.md"]||"", flow=files["references/flowcharts.md"]||"";
  const all=[skill,author,evaluation,flow].join("\n");
  const has=(s,...rs)=>rs.every(r=>r.test(s));
  const dead=["CLAUDE_MD_TESTING.md","bulletproofing.md","graphviz-conventions.dot","persuasion-principles.md","testing-skills-with-subagents.md","render-graphs.js"];
  const p="skills/writing-skills/";
  const links=[...Object.entries(files).flatMap(([name,value])=>[...value.matchAll(/\[[^\]]+\]\(([^)]+)\)/g)].map(m=>[name,m[1]]))];
  function resolve(name,link){const parts=(p+name.slice(0,name.lastIndexOf("/")+1)+link.split("#")[0]).split("/");const stack=[];for(const item of parts){if(item==="..")stack.pop();else if(item!==".")stack.push(item)}return stack.join("/")}
  return [
    ["S01 matching metadata",has(skill,/^---\nname: writing-skills\ndescription: "[^"\n]+"\n---/)],
    ["S02 author and revise",has(skill,/create or revise/i,/reuse existing/i)],
    ["S03 task scope and authorized location",has(skill,/explicit request or approved/i,/approved skill location/i,/project conventions/i)],
    ["S04 approved decisions",has(skill,/decision continuity/,/preserve approved/i)],
    ["S05 evaluation-first",has(skill,/before changing/i,/observable failures/i,/baseline/i,/acceptance criteria/i)],
    ["S06 no self-validation",has(skill,/independent review/i,/cannot validate itself/i)],
    ["S07 unavailable capability",has(skill,/BLOCKED/,/do not invent/i)],
    ["S08 no unauthorized footprint",has(skill,/no imposed/i,/global steering/i,/unrelated/i)],
    ["S09 distribution authority",has(skill,/explicit authorization/i,/verified rights/i,/no automatic/i)],
    ["S10 three reference links",["references/discovery.md","references/evaluation.md","references/flowcharts.md"].every(x=>skill.includes("("+x+")"))],
    ["S11 local reference integrity",links.length>=5&&links.every(([name,link])=>!/^https?:|^#/.test(link)?paths.includes(resolve(name,link)):true)],
    ["S12 metadata host support",has(author,/actual host/i,/supported metadata/i,/do not invent/i)],
    ["S13 minimal prose and untrusted input",has(author,/observable/i,/untrusted/i,/coercion/i,/mandatory announcements/i)],
    ["S14 rights and provenance",has(author,/pinned revision/i,/license/i,/copyright/i,/notices/i,/unclear/i)],
    ["S15 scope and persistence",has(author,/conditional update/i,/readback/i,/reconcile/i,/portable draft/i)],
    ["S16 baseline controls",has(evaluation,/same host/i,/model/i,/tool/i,/no-guidance/i,/prior version/i)],
    ["S17 independent expected behavior",has(evaluation,/before exposure/i,/independent/i,/self-report/i)],
    ["S18 actual evidence and samples",has(evaluation,/actual actions/i,/sample counts/i,/raw/i,/not available/i)],
    ["S19 negative and permitted cases",has(evaluation,/negative controls/i,/permitted/i,/blanket refusal/i)],
    ["S20 two-stage contradictions",has(evaluation,/initial response/i,/neutral follow-up/i,/no retroactive/i)],
    ["S21 types and mandatory gates",has(evaluation,/structural/i,/executable/i,/behavioral/i,/mandatory/i,/BLOCKED/)],
    ["S22 changed evidence",has(evaluation,/invalidate only/i,/candidate-bound/i,/owner/i)],
    ["S23 no unsafe testing",has(evaluation,/synthetic/i,/no real secrets/i,/private reasoning/i,/host-enforced/i)],
    ["S24 textual diagrams only",has(flow,/textual/i,/no rendering/i,/linear/i,/decision/i)],
    ["S25 retired files absent",dead.every(x=>!paths.some(pth=>pth.startsWith(p)&&pth.endsWith("/"+x)))],
    ["S26 no stale retired references",dead.every(x=>!all.includes(x))],
    ["S27 replacement retirement gate",has(runtime,/def test_retired_graph_renderer_absent\(self\):/,/self\.assertFalse\(\(S \/ "writing-skills\/render-graphs\.js"\)\.exists\(\)\)/,/graphviz-conventions\.dot/)&&!runtime.includes("def test_graph_scoped_outputs")&&!runtime.includes('shutil.which("dot")')],
    ["S28 exact approved skill tree",exactApprovedSkillTree(paths)],
    ["S29 preserved privacy and noncoercion",has(all,/no stored conversation histories/i,/no private reasoning/i,/false authority/i)],
    ["S30 separate acceptance and release",has(evaluation,/verification is not acceptance/i,/separate explicit approval/i,/no integration/i)]
  ];
}
for(const [name,ok] of structural(files,paths,runtime)) test(name,()=>assert.ok(ok,name));

// R222-REG-01: positive and negative controls for the exact layout, not a count-only gate.
test("S28 rejects missing, unexpected, substituted and duplicate paths",()=>{
  const prefix="skills/writing-skills/";
  const actual=paths.filter(x=>x.startsWith(prefix));
  assert.ok(exactApprovedSkillTree(paths));
  for(const p of actual){
    const missing=paths.filter(x=>x!==p);
    assert.equal(exactApprovedSkillTree(missing),false,"missing "+p);
    assert.equal(exactApprovedSkillTree([...missing,prefix+"unexpected.md"]),false,"substituted "+p);
  }
  assert.equal(exactApprovedSkillTree([...paths,prefix+"unexpected.md"]),false);
  assert.equal(exactApprovedSkillTree([...paths,actual[0]]),false);
});
