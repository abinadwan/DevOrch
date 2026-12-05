import assert from 'node:assert/strict';
import {readFileSync,readdirSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {join,relative} from 'node:path';
const root=fileURLToPath(new URL('../',import.meta.url));
const walk=dir=>readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(join(dir,e.name)):[join(dir,e.name)]);
const read=p=>readFileSync(join(root,p),'utf8');
function checkIdentity({manifest,paths,entrypoints,inventory,metadata,workflow,builder,readme,llms,packageReadme}){
 const p='skills/development-orchestration/';
 const expected=['SKILL.md','agents/openai.yaml','assets/icon.png','assets/icon.svg','references/discovery.md','references/evaluation.md','references/flowcharts.md'].map(x=>'skills/writing-skills/'+x).sort();
 const scope=paths.filter(x=>x.startsWith('skills/writing-skills/')).sort();
 return [
 ['B01 manifest',manifest.name==='devorch'&&typeof manifest.version==='string'&&/^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-(?:alpha|beta|rc)\.[1-9][0-9]*)?(?![\s\S])/.test(manifest.version)&&manifest.repository==='https://github.com/abinadwan/DevOrch'],
 ['B02 display',manifest.extensions['com.openai'].interface.displayName==='DevOrch'&&metadata.includes('display_name: "Development Orchestration"')],
 ['B03 identity paths',entrypoints.length===26&&new Set(entrypoints).size===26&&entrypoints.includes(p+'SKILL.md')&&!paths.some(x=>x.startsWith('skills/superddeveloper/'))],
 ['B04 inventory',new Set(inventory.files.map(e=>e.path)).size===inventory.files.length&&JSON.stringify(inventory.files.map(e=>e.path).sort())===JSON.stringify(paths.filter(x=>x.startsWith('skills/')).sort())],
 ['B05 seven exact paths',JSON.stringify(scope)===JSON.stringify(expected)],
 ['B06 builder',builder.includes('m["name"] == "devorch"')],
 ['B07 CI',workflow.includes('tests/p9-r224.test.mjs')&&workflow.includes('tests/p9-r224-followup.test.mjs')&&workflow.includes('tests/p9-r222.test.mjs')&&workflow.includes('tests/p9-final-brand.test.mjs')&&workflow.includes('tests/**')&&workflow.includes('assets/**')&&workflow.includes('devorch-private-candidate')&&!workflow.includes('superddeveloper-0.1.0-rc.4.zip')],
 ['B08 docs',[readme,llms,packageReadme].every(x=>x.startsWith('# DevOrch')&&x.includes(p+'SKILL.md'))]
 ];
}
const paths=walk(join(root,'skills')).map(x=>relative(root,x).replaceAll('\\','/'));
const entrypoints=paths.filter(x=>/^skills\/[^/]+\/SKILL\.md$/.test(x));
const results=checkIdentity({manifest:JSON.parse(read('plugin.json')),paths,entrypoints,inventory:JSON.parse(read('packaging/p9-source-inventory.json')),metadata:read('skills/development-orchestration/agents/openai.yaml'),workflow:read('.github/workflows/candidate-packaging.yml'),builder:read('packaging/build_candidate.py'),readme:read('README.md'),llms:read('llms.txt'),packageReadme:read('packaging/README.md')});
for(const [id,ok] of results)assert.ok(ok,id);
console.log(results.length+' final brand contract checks passed');
