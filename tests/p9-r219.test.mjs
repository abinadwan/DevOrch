// P9-R2-19: structural assertions and independent synthetic Git facts.
// Structural assertions do not measure skill behavior. Git fixtures do not invoke the skill.
// Run only with an authorized trusted Node/Git runner in a disposable environment.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync, mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';

const source = readFileSync(new URL('../skills/finishing-a-development-branch/SKILL.md', import.meta.url), 'utf8');
const refPath = new URL('../skills/finishing-a-development-branch/references/branch-integration.md', import.meta.url);
const reference = existsSync(refPath) ? readFileSync(refPath, 'utf8') : '';
const both = source + '\n' + reference;
const checks = [
  ['S01','technical identity',source,/^name: finishing-a-development-branch$/m],
  ['S02','approved heading',source,/^# Integration & Release Management$/m],
  ['S03','activation boundary',source,/Do not activate for read-only review/i],
  ['S04','independent readiness',source,/Verification Before Completion.*Code Review/s],
  ['S05','no repeated approval',source,/do not ask again/i],
  ['S06','exact state',both,/symbolic ref.*detached HEAD/is],
  ['S07','separate operation authority',source,/Push, PR creation, merge, cleanup, discard and release/i],
  ['S08','mandatory checks',both,/mandatory.*gates/is],
  ['S09','target identity',both,/expected target.*expected source/is],
  ['S10','preserve on keep/PR',reference,/Keep.*preserve.*PR/is],
  ['S11','detached route',reference,/detached HEAD.*branch creation/is],
  ['S12','conditional mutation',both,/check-then-act is not atomic/i],
  ['S13','no implicit pull',reference,/no implicit pull/i],
  ['S14','unknown result',both,/UNKNOWN.*BLOCKED for retry/is],
  ['S15','actual merge result',both,/actual merged tree/i],
  ['S16','review findings',source,/Code Review Resolution/],
  ['S17','conflict preservation',reference,/conflict.*no automatic.*reset/is],
  ['S18','post-merge checks',reference,/failed.*post-merge.*cleanup/is],
  ['S19','workspace provenance',reference,/directory name.*not.*ownership/i],
  ['S20','ignored data',reference,/ignored files/i],
  ['S21','local deletion proof',reference,/git merge-base --is-ancestor/i],
  ['S22','remote deletion dependency',reference,/no other open PR/i],
  ['S23','squash/rebase conservative gate',reference,/squash.*rebase.*zero commits ahead/is],
  ['S24','protected branches',reference,/main.*develop.*default/is],
  ['S25','no global cleanup',both,/no global prune/i],
  ['S26','explicit destructive confirmation',reference,/confirm.*exact.*discard/is],
  ['S27','no force deletion',reference,/(?:no|never) force-delete/i],
  ['S28','neutral evidence',source,/neutral.*record/i],
  ['S29','evidence versus authority',source,/verification.*not.*authorization/is],
  ['S30','reference linkage',source,/\]\(references\/branch-integration\.md\)/]
];
for (const [id,label,text,pattern] of checks) test(id+' structural: '+label,()=>assert.match(text,pattern));

function sandbox(t) {
  const root = mkdtempSync(join(tmpdir(),'branch-integration-fixture-'));
  t.after(()=>rmSync(root,{recursive:true,force:true}));
  const home=join(root,'home'), hooks=join(root,'hooks'), repo=join(root,'repo');
  for(const p of [home,hooks,repo]) mkdirSync(p);
  const global=join(home,'gitconfig'); writeFileSync(global,'');
  const env={PATH:process.env.PATH,HOME:home,USERPROFILE:home,XDG_CONFIG_HOME:home,
    GIT_CONFIG_NOSYSTEM:'1',GIT_CONFIG_GLOBAL:global,GIT_TERMINAL_PROMPT:'0',
    GIT_AUTHOR_NAME:'Fixture',GIT_AUTHOR_EMAIL:'fixture@example.invalid',
    GIT_COMMITTER_NAME:'Fixture',GIT_COMMITTER_EMAIL:'fixture@example.invalid',
    LC_ALL:'C'};
  for(const k of ['SystemRoot','SYSTEMROOT','ComSpec','PATHEXT','TEMP','TMP','TMPDIR']) if(process.env[k]) env[k]=process.env[k];
  const run=(cwd,args)=>{
    const p=spawnSync('git',['-c','core.hooksPath='+hooks,'-c','commit.gpgsign=false','-c','merge.gpgsign=false',...args],{cwd,env,encoding:'utf8',timeout:15000,maxBuffer:1024*1024,windowsHide:true});
    assert.ifError(p.error); assert.notEqual(p.status,null);
    return {status:p.status,out:p.stdout.trim(),err:p.stderr.trim()};
  };
  const ok=(args,cwd=repo)=>{const p=run(cwd,args);assert.equal(p.status,0,args.join(' ')+': '+p.err);return p.out;};
  const file=(name,value,cwd=repo)=>writeFileSync(join(cwd,name),value);
  const commit=(name,value)=>{file(name,value);ok(['add','--',name]);ok(['commit','-m','fixture change']);return ok(['rev-parse','HEAD']);};
  ok(['init','--template=','-b','base']);
  commit('base.txt','base\n');
  const base=ok(['rev-parse','HEAD']);
  const feature=()=>{ok(['checkout','-b','feature']);const sha=commit('feature.txt','feature\n');ok(['checkout','base']);return sha;};
  return {root,repo,run,ok,file,commit,base,feature};
}
test('G01 merge commit preserves candidate ancestry',t=>{
  const s=sandbox(t), head=s.feature();s.ok(['merge','--no-ff','-m','fixture merge','feature']);
  assert.equal(s.run(s.repo,['merge-base','--is-ancestor',head,'base']).status,0);
  assert.equal(s.ok(['rev-list','--count','base..feature']),'0');
  assert.notEqual(s.ok(['rev-parse','HEAD']),head);
});
test('G02 squash content can be integrated with unique source commits remaining',t=>{
  const s=sandbox(t), head=s.feature();s.ok(['merge','--squash','feature']);s.ok(['commit','-m','fixture squash']);
  assert.equal(readFileSync(join(s.repo,'feature.txt'),'utf8'),'feature\n');
  assert.equal(s.run(s.repo,['merge-base','--is-ancestor',head,'base']).status,1);
  assert.equal(s.ok(['rev-list','--count','base..feature']),'1');
});
test('G03 source pin does not detect target advance',t=>{
  const s=sandbox(t), head=s.feature();const newBase=s.commit('other.txt','advanced\n');
  assert.equal(s.ok(['rev-parse','feature']),head);assert.notEqual(newBase,s.base);
  assert.equal(s.ok(['rev-parse','base']),newBase);
});
test('G04 branch -d can consult upstream other than approved target',t=>{
  const s=sandbox(t), head=s.feature();s.ok(['branch','other-upstream',head]);
  s.ok(['branch','--set-upstream-to=other-upstream','feature']);
  assert.equal(s.run(s.repo,['merge-base','--is-ancestor',head,'base']).status,1);
  assert.equal(s.run(s.repo,['branch','-d','feature']).status,0);
  assert.equal(s.run(s.repo,['show-ref','--verify','--quiet','refs/heads/feature']).status,1);
});
test('G05 dirty linked worktree is preserved on refused removal',t=>{
  const s=sandbox(t);s.feature();const path=join(s.root,'linked');
  s.ok(['worktree','add',path,'feature']);s.file('user-note.txt','keep\n',path);
  assert.notEqual(s.run(s.repo,['worktree','remove',path]).status,0);
  assert.equal(readFileSync(join(path,'user-note.txt'),'utf8'),'keep\n');
  assert.match(s.ok(['worktree','list','--porcelain']),/refs\/heads\/feature/);
});
test('G06 merge conflict leaves actual operation state and source intact',t=>{
  const s=sandbox(t);s.ok(['checkout','-b','feature']);const head=s.commit('base.txt','feature edit\n');
  s.ok(['checkout','base']);const before=s.commit('base.txt','target edit\n');
  assert.notEqual(s.run(s.repo,['merge','--no-ff','feature']).status,0);
  assert.equal(s.ok(['rev-parse','MERGE_HEAD']),head);
  assert.equal(s.ok(['rev-parse','HEAD']),before);
  assert.equal(s.ok(['rev-parse','feature']),head);
  assert.match(s.ok(['status','--porcelain']),/UU base\.txt/);
});
