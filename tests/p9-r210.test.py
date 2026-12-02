#!/usr/bin/env python3
"""Targeted R2-10 shared-helper tests. Run only in an authorized isolated host."""
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / 'skills/subagent-driven-development/scripts/workspace.py'

class HelperTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        self.git('init', '-q')
        self.git('config', 'user.name', 'Synthetic')
        self.git('config', 'user.email', 'test@example.invalid')
        self.plan = self.repo / 'plan.md'
        self.plan.write_text('### Task 1: First\nbody\n#### Task 1a: Child\nchild\n### Task 2: Other\nother\n')
        self.git('add', 'plan.md')
        self.git('commit', '-qm', 'fixture')
        self.base = self.git('rev-parse', 'HEAD')
        self.state = self.root / 'state'
        self.state.mkdir(mode=0o700)
        self.env = dict(os.environ, TASK_WORKSPACE=str(self.state))
        self.addCleanup(self.tmp.cleanup)

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.repo, text=True, timeout=15).strip()

    def helper(self, action, *args, env=None):
        return subprocess.run([sys.executable, str(HELPER), action, *map(str, args)],
                              cwd=self.repo, env=self.env if env is None else env,
                              capture_output=True, text=True, timeout=20)

    def ok(self, action, *args, env=None):
        r = self.helper(action, *args, env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r

    def start(self, task='1', env=None):
        return self.ok('start', self.plan, task, env=env)

    def done(self, *command, task='1', base=None, env=None, options=()):
        return self.helper('done', self.plan, task, base or self.base, *options, '--', *command, env=env)

    def records(self, task='1', state=None):
        return [json.loads(p.read_text()) for p in (state or self.state).glob(f'task-{task}-test-*.json')]

    def commit_file(self, name, text):
        p = self.repo / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        self.git('add', '--', name)
        self.git('commit', '-qm', 'update')
        return self.git('rev-parse', 'HEAD')

    def test_canonical_ids_and_subtasks(self):
        self.plan.write_text('### Task GMC-01: Main\nmain\n#### Task GMC-01.1: Child\nchild\n### Task GMC-02: Next\nprivate\n### Task WF-01: Decision\nwf\n### Task P9-R2-10: Audit\naudit\n')
        for ident in ('GMC-01','WF-01','P9-R2-10','GMC-01.1'):
            self.ok('brief', self.plan, ident)
        data = (self.state / 'task-GMC-01-brief.md').read_text()
        self.assertIn('child', data)
        self.assertNotIn('private', data)

    def test_section_boundary_and_fences(self):
        self.plan.write_text('### Task 1: Main\n```md\n### Task 99: Fake\n```\n#### Notes\ninside\n## Global\nPRIVATE_OTHER_SECTION\n### Task 2: Next\nother\n')
        self.ok('brief', self.plan, '1')
        text = (self.state / 'task-1-brief.md').read_text()
        self.assertIn('### Task 99: Fake', text)
        self.assertIn('inside', text)
        self.assertNotIn('PRIVATE_OTHER_SECTION', text)

    def test_duplicate_and_unclosed_fence_refused_before_write(self):
        for content in ('### Task 1: A\n### Task 1: B\n', '### Task 1: A\n```\n### Task 2: B\n'):
            self.plan.write_text(content)
            self.assertNotEqual(self.helper('brief', self.plan, '1').returncode, 0)
            self.assertEqual(list(self.state.iterdir()), [])

    def test_invalid_task_ids_refused_before_write(self):
        for ident in ('../invalid', 'task/01', 'GMC--01', 'GMC.-01', 'GMC', 'A'*64+'1'):
            self.assertNotEqual(self.helper('brief', self.plan, ident).returncode, 0)
        self.assertEqual(list(self.state.iterdir()), [])

    def test_legacy_id_and_private_idempotent_brief(self):
        self.ok('brief', self.plan, '1')
        p = self.state / 'task-1-brief.md'
        self.assertIn('child', p.read_text())
        self.assertNotIn('other', p.read_text())
        self.assertEqual(p.stat().st_mode & 0o777, 0o600)
        self.ok('brief', self.plan, '1')
        self.assertFalse((self.repo / '.gitignore').exists())

    def test_plan_byte_limit_before_read(self):
        self.plan.write_text('### Task 1: Large\n' + 'é'*1_100_000)
        self.assertNotEqual(self.helper('brief', self.plan, '1').returncode, 0)
        self.assertEqual(list(self.state.iterdir()), [])

    def test_plan_alias_refused(self):
        alias = self.root / 'alias.md'
        alias.symlink_to(self.plan)
        self.assertNotEqual(self.helper('brief', alias, '1').returncode, 0)
        self.assertEqual(list(self.state.iterdir()), [])

    def test_owner_bound_to_plan_content(self):
        self.ok('workspace', self.plan)
        old = (self.state / 'owner.json').read_bytes()
        self.plan.write_text('### Task 1: changed\n')
        self.assertNotEqual(self.helper('workspace', self.plan).returncode, 0)
        self.assertEqual((self.state / 'owner.json').read_bytes(), old)

    def test_unsafe_nonempty_and_symlink_workspace(self):
        self.state.chmod(0o755)
        self.assertNotEqual(self.helper('workspace', self.plan).returncode, 0)
        self.state.chmod(0o700)
        p = self.state / 'user.txt'
        p.write_text('preserve')
        self.assertNotEqual(self.helper('workspace', self.plan).returncode, 0)
        self.assertEqual(p.read_text(), 'preserve')
        p.unlink()
        alias = self.root / 'alias'
        alias.symlink_to(self.state, target_is_directory=True)
        self.assertNotEqual(self.helper('workspace', self.plan, env=dict(self.env, TASK_WORKSPACE=str(alias))).returncode, 0)

    def test_workspace_lock_refuses_concurrent_owner(self):
        fd = os.open(self.state, os.O_RDONLY | os.O_DIRECTORY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.assertNotEqual(self.helper('workspace', self.plan).returncode, 0)
            self.assertEqual(list(self.state.iterdir()), [])
        finally:
            os.close(fd)
        self.ok('workspace', self.plan)

    def test_git_env_refused_even_in_repo_action(self):
        r = self.helper('repo', env=dict(self.env, GIT_DIR=str(self.repo / '.git')))
        self.assertNotEqual(r.returncode, 0)

    def test_done_requires_actual_start_and_plan_task(self):
        for ident in ('1','99'):
            r = self.done(sys.executable, '-c', 'open("ran", "w").write("bad")', task=ident)
            self.assertNotEqual(r.returncode, 0)
            self.assertFalse((self.repo / 'ran').exists())
            self.assertEqual(self.records(ident), [])

    def test_start_is_bound_to_original_base(self):
        self.start()
        newer = self.commit_file('new.txt', 'new')
        self.assertNotEqual(newer, self.base)
        r = self.start()
        self.assertIn('base: '+self.base, r.stdout)
        self.assertNotEqual(self.done(sys.executable, '-c', 'pass', base=newer).returncode, 0)

    def test_done_evidence_fingerprint_and_privacy(self):
        self.start()
        secret = 'SYNTHETIC_SECRET_DO_NOT_RECORD'
        r = self.done(sys.executable, '-c', 'import sys; print(sys.argv[1]); open("untracked", "w").write("new"); sys.exit(7)', secret)
        self.assertEqual(r.returncode, 7, r.stderr)
        record, = self.records()
        self.assertEqual(record.get('schemaVersion'), 2)
        self.assertEqual(record.get('exitCode'), 7)
        self.assertEqual(record.get('acceptance'), 'not-verified')
        self.assertEqual(record.get('candidate'), self.base)
        self.assertRegex(record.get('worktreeBefore',''), r'^[0-9a-f]{64}$')
        self.assertNotEqual(record['worktreeBefore'], record['worktreeAfter'])
        self.assertGreaterEqual(record.get('durationMs',-1), 0)
        self.assertFalse(record.get('timedOut'))
        self.assertNotIn(secret, r.stdout+r.stderr)
        self.assertFalse(any(secret.encode() in p.read_bytes() for p in self.state.iterdir()))
        self.assertEqual(self.done(sys.executable,'-c','pass').returncode, 0)
        self.assertEqual(len(self.records()), 2)

    def test_staged_and_unstaged_changes_fingerprinted(self):
        tracked = self.repo / 'tracked.txt'
        tracked.write_text('one')
        self.git('add','tracked.txt')
        self.git('commit','-qm','tracked fixture')
        self.base = self.git('rev-parse','HEAD')
        self.start()
        self.assertEqual(self.done(sys.executable,'-c','pass').returncode,0)
        a, = self.records()
        self.assertRegex(a.get('worktreeBefore',''),r'^[0-9a-f]{64}$')
        tracked.write_text('two')
        self.git('add','tracked.txt')
        self.assertEqual(self.done(sys.executable,'-c','pass').returncode,0)
        b, = [x for x in self.records() if x != a]
        self.assertNotEqual(a.get('worktreeBefore'), b.get('worktreeBefore'))
        tracked.write_text('three')
        self.assertEqual(self.done(sys.executable,'-c','pass').returncode,0)
        c, = [x for x in self.records() if x not in (a,b)]
        self.assertNotEqual(b.get('worktreeBefore'), c.get('worktreeBefore'))

    def test_project_local_workspace_does_not_pollute_fingerprint(self):
        local = self.repo / 'private-state'
        local.mkdir(mode=0o700)
        env = dict(self.env, TASK_WORKSPACE=str(local))
        self.start(env=env)
        self.assertEqual(self.done(sys.executable,'-c','pass',env=env).returncode,0)
        a, = self.records(state=local)
        self.assertTrue(a.get('worktreeBefore'))
        self.assertEqual(self.done(sys.executable,'-c','pass',env=env).returncode,0)
        b, = [x for x in self.records(state=local) if x!=a]
        self.assertTrue(a.get('worktreeBefore'))
        self.assertEqual(a.get('worktreeBefore'), b.get('worktreeBefore'))

    def test_timeout_records_failure_and_stops_process_group(self):
        self.start()
        code = 'import subprocess,sys,time; subprocess.Popen([sys.executable,"-c","import time; time.sleep(2); open(\\\"late\\\",\\\"w\\\").write(\\\"bad\\\")"]); time.sleep(3)'
        r = self.done(sys.executable,'-c',code,env=dict(self.env,TASK_TIMEOUT_SECONDS='1'))
        self.assertEqual(r.returncode,124,r.stderr)
        record, = self.records()
        self.assertTrue(record.get('timedOut'))
        self.assertEqual(record.get('acceptance'),'not-verified')
        import time
        time.sleep(2.2)
        self.assertFalse((self.repo/'late').exists())

    def test_start_failure_records_no_acceptance(self):
        self.start()
        r = self.done('/nonexistent/synthetic-executable')
        self.assertNotEqual(r.returncode,0)
        self.assertEqual(len(self.records()),1)
        record, = self.records()
        self.assertEqual(record.get('outcome'),'start-error')
        self.assertEqual(record.get('acceptance'),'not-verified')
        self.assertIsNone(record.get('exitCode'))

    def test_pending_attempt_cannot_be_replayed(self):
        self.start()
        self.assertEqual(self.done(sys.executable,'-c','pass').returncode,0)
        record, = self.state.glob('task-1-test-*.json')
        record.unlink()  # Synthetic missing evidence after a prior attempted action.
        r = self.done(sys.executable,'-c','open("replayed","w").write("bad")')
        self.assertNotEqual(r.returncode,0)
        self.assertFalse((self.repo/'replayed').exists())

    def test_review_requires_explicit_literal_scope(self):
        head = self.commit_file('a[1].txt', 'inside\n')
        self.assertNotEqual(self.helper('review',self.plan,self.base,head).returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])
        self.ok('review',self.plan,self.base,head,'--','a[1].txt')
        diff = self.state / f'review-{self.base}..{head}.diff'
        self.assertIn('+inside',diff.read_text())
        self.assertEqual(diff.stat().st_mode & 0o777,0o600)

    def test_review_rejects_outside_scope_and_rename(self):
        self.commit_file('allowed.txt','allowed')
        head = self.commit_file('outside.txt','SYNTHETIC_OTHER')
        self.assertNotEqual(self.helper('review',self.plan,self.base,head,'--','allowed.txt').returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])
        self.assertNotEqual(self.helper('review',self.plan,self.base,head,'--','../outside').returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])

    def test_structured_summary_only_when_explicit_and_private(self):
        self.start()
        code = 'import os,json; p=os.path.join(os.environ["TASK_WORKSPACE"],"summary-run.json"); fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,b\'{"passed":2,"failed":0,"skipped":1}\'); os.close(fd)'
        r = self.done(sys.executable,'-c',code,options=('--test-id','unit-1','--summary','summary-run.json'))
        self.assertEqual(r.returncode,0,r.stderr)
        record, = self.records()
        self.assertEqual(record.get('testId'),'unit-1')
        self.assertEqual(record.get('summary'),{'passed':2,'failed':0,'skipped':1})
        self.assertNotEqual(self.done(sys.executable,'-c','pass',options=('--summary','summary-run.json')).returncode,0)

    def test_sensitive_environment_not_inherited(self):
        self.start()
        r = self.done(sys.executable,'-c','import os,sys; sys.exit(1 if "SYNTHETIC_SECRET" in os.environ else 0)',env=dict(self.env,SYNTHETIC_SECRET='secret'))
        self.assertEqual(r.returncode,0,r.stderr)

    def test_existing_artifact_symlink_preserved(self):
        self.ok('workspace',self.plan)
        outside = self.root/'outside'
        outside.write_text('preserve')
        (self.state/'task-1-brief.md').symlink_to(outside)
        self.assertNotEqual(self.helper('brief',self.plan,'1').returncode,0)
        self.assertEqual(outside.read_text(),'preserve')

    def test_child_outliving_parent_is_not_success(self):
        self.start()
        code = 'import subprocess,sys; subprocess.Popen([sys.executable,"-c","import time; time.sleep(1.3); open(\\\"late\\\",\\\"w\\\").write(\\\"bad\\\")"])'
        r = self.done(sys.executable,'-c',code)
        self.assertNotEqual(r.returncode,0)
        record, = self.records()
        self.assertEqual(record.get('outcome'),'execution-error')
        import time
        time.sleep(1.5)
        self.assertFalse((self.repo/'late').exists())

    def test_attempt_binding_mismatch_refuses_replay(self):
        self.start()
        self.assertEqual(self.done(sys.executable,'-c','pass').returncode,0)
        p, = self.state.glob('task-1-test-*.json')
        record = json.loads(p.read_text())
        record['before'] = '0'*40
        p.write_text(json.dumps(record))
        r = self.done(sys.executable,'-c','open("replayed","w").write("bad")')
        self.assertNotEqual(r.returncode,0)
        self.assertFalse((self.repo/'replayed').exists())

    def test_noncanonical_dotdot_plan_refused(self):
        other = self.root/'other'/'sub'
        other.mkdir(parents=True)
        alias = self.repo/'alias'
        alias.symlink_to(other, target_is_directory=True)
        (other.parent/'plan.md').write_text('### Task 1: Wrong plan\n')
        path = alias/'..'/'plan.md'
        self.assertNotEqual(self.helper('brief',path,'1').returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])

    def test_ambiguous_html_comment_task_refused(self):
        self.plan.write_text('### Task 1: Main\n<!--\n### Task 99: Hidden\n-->\n### Task 2: Other\n')
        self.assertNotEqual(self.helper('brief',self.plan,'1').returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])

    def test_case_colliding_tasks_refused(self):
        self.plan.write_text('### Task GMC-01: Main\n### Task gmc-01: Collision\n')
        self.assertNotEqual(self.helper('brief',self.plan,'GMC-01').returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])

    def test_duplicate_summary_keys_are_incomplete(self):
        self.start()
        code = 'import os; p=os.path.join(os.environ["TASK_WORKSPACE"],"summary-dupe.json"); fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,b\'{"passed":0,"passed":2,"failed":0,"skipped":0}\'); os.close(fd)'
        r = self.done(sys.executable,'-c',code,options=('--summary','summary-dupe.json'))
        self.assertNotEqual(r.returncode,0)
        record, = self.records()
        self.assertEqual(record.get('outcome'),'evidence-incomplete')
        self.assertNotIn('summary',record)

    def test_tracked_workspace_refused(self):
        local = self.repo/'private-state'
        local.mkdir(mode=0o700)
        self.commit_file('private-state/tracked.txt','preserve')
        r = self.helper('workspace',self.plan,env=dict(self.env,TASK_WORKSPACE=str(local)))
        self.assertNotEqual(r.returncode,0)
        self.assertEqual((local/'tracked.txt').read_text(),'preserve')
        self.assertFalse((local/'owner.json').exists())

    def test_review_actual_rename_crossing_scope_refused(self):
        base = self.commit_file('allowed.txt','fixture')
        self.git('mv','allowed.txt','outside.txt')
        self.git('commit','-qm','rename')
        head = self.git('rev-parse','HEAD')
        self.assertNotEqual(self.helper('review',self.plan,base,head,'--','allowed.txt').returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])
        self.ok('review',self.plan,base,head,'--','allowed.txt','outside.txt')

    def test_review_output_limit_before_artifact(self):
        head = self.commit_file('large.txt','x'*8_100_000+'\n')
        self.assertNotEqual(self.helper('review',self.plan,self.base,head,'--','large.txt').returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])

    def test_ignored_file_and_symlink_identity(self):
        self.base = self.commit_file('.gitignore','ignored.txt\n')
        ignored = self.repo/'ignored.txt'
        ignored.write_text('first')
        external = self.root/'outside'
        external.write_text('outside')
        (self.repo/'link').symlink_to(external)
        self.start()
        self.assertEqual(self.done(sys.executable,'-c','pass').returncode,0)
        a, = self.records()
        external.write_text('outside changed')
        self.assertEqual(self.done(sys.executable,'-c','pass').returncode,0)
        b, = [r for r in self.records() if r != a]
        self.assertEqual(a['worktreeBefore'],b['worktreeBefore'])
        ignored.write_text('second')
        self.assertEqual(self.done(sys.executable,'-c','pass').returncode,0)
        c, = [r for r in self.records() if r not in (a,b)]
        self.assertNotEqual(b['worktreeBefore'],c['worktreeBefore'])

    def test_branch_change_refuses_done(self):
        self.start()
        self.git('checkout','-qb','other-branch')
        self.assertNotEqual(self.done(sys.executable,'-c','pass').returncode,0)
        self.assertEqual(self.records(),[])

    def test_git_path_injection_not_executed(self):
        fake = self.root/'bin'
        fake.mkdir()
        p = fake/'git'
        p.write_text('#!/bin/sh\ntouch injected\nexit 99\n')
        p.chmod(0o700)
        self.ok('repo',env=dict(self.env,PATH=str(fake)+':'+os.environ['PATH']))
        self.assertFalse((self.repo/'injected').exists())

    def test_concurrent_briefs_preserve_complete_artifacts(self):
        processes = [subprocess.Popen([sys.executable,str(HELPER),'brief',str(self.plan),ident],cwd=self.repo,env=self.env,stdout=subprocess.PIPE,stderr=subprocess.PIPE) for ident in ('1','2')]
        for p in processes:
            p.communicate(timeout=20)
            self.assertIn(p.returncode,(0,2))
        for ident in ('1','2'):
            self.ok('brief',self.plan,ident)
        self.assertEqual((self.state/'task-1-brief.md').read_text(),'### Task 1: First\nbody\n#### Task 1a: Child\nchild\n')
        self.assertEqual((self.state/'task-2-brief.md').read_text(),'### Task 2: Other\nother\n')
        self.assertFalse(any(p.name.startswith('.pending-') for p in self.state.iterdir()))

    def test_worktree_binding_evidence_fields(self):
        sub = self.repo/'sub'
        sub.mkdir()
        self.start()
        r = self.done(sys.executable,'-c','pass',options=('--test-id','unit-2'))
        self.assertEqual(r.returncode,0,r.stderr)
        record, = self.records()
        self.assertEqual(record.get('workingDirectory'),'.')
        self.assertEqual(record.get('environmentPolicy'),'sanitized-system-path-v1')
        self.assertEqual(record.get('timeoutSeconds'),120)
        self.assertTrue(record.get('branch','').startswith('refs/heads/'))

    def wrapper(self, skill, name, *args, env=None):
        path = ROOT / 'skills' / skill / 'scripts' / name
        return subprocess.run([str(path), *map(str,args)],cwd=self.repo,
                              env=self.env if env is None else env,
                              capture_output=True,text=True,timeout=20)

    def test_six_original_wrappers_and_hyphen_id(self):
        self.plan.write_text('### Task GMC-01: Main\nbody\n### Task GMC-02: Next\nother\n')
        self.git('add','plan.md')
        self.git('commit','-qm','canonical ids')
        self.base = self.git('rev-parse','HEAD')
        sdd = 'subagent-driven-development'
        direct = 'executing-plans'
        for skill,name,args in (
            (sdd,'sdd-repo',('-C',self.repo,'--with-commit')),
            (sdd,'sdd-workspace',(self.plan,)),
            (sdd,'task-brief',(self.plan,'GMC-02')),
            (direct,'task-start',(self.plan,'GMC-01'))):
            r = self.wrapper(skill,name,*args)
            self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual((self.state/'task-GMC-01-brief.md').read_text(),'### Task GMC-01: Main\nbody\n')
        self.assertEqual((self.state/'owner.json').stat().st_mode & 0o777,0o600)
        for code in (0,7):
            r = self.wrapper(direct,'task-done',self.plan,'GMC-01',self.base,'--',sys.executable,'-c',f'raise SystemExit({code})')
            self.assertEqual(r.returncode,code,r.stderr)
        records = self.records('GMC-01')
        self.assertEqual(sorted(r['exitCode'] for r in records),[0,7])
        self.assertTrue(all(r['acceptance']=='not-verified' for r in records))
        head = self.commit_file('product.txt','fixture')
        r = self.wrapper(sdd,'review-package',self.plan,self.base,head,'--','product.txt')
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertTrue((self.state/f'review-{self.base}..{head}.diff').is_file())

    def test_direct_wrapper_refuses_unsafe_workspace_and_invalid_id(self):
        direct = 'executing-plans'
        self.state.chmod(0o755)
        r = self.wrapper(direct,'task-start',self.plan,'1')
        self.assertNotEqual(r.returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])
        self.state.chmod(0o700)
        r = self.wrapper(direct,'task-start',self.plan,'../invalid')
        self.assertNotEqual(r.returncode,0)
        self.assertEqual(list(self.state.iterdir()),[])

    def test_direct_wrapper_timeout(self):
        direct = 'executing-plans'
        self.assertEqual(self.wrapper(direct,'task-start',self.plan,'1').returncode,0)
        r = self.wrapper(direct,'task-done',self.plan,'1',self.base,'--',sys.executable,'-c','import time; time.sleep(3)',env=dict(self.env,TASK_TIMEOUT_SECONDS='1'))
        self.assertEqual(r.returncode,124,r.stderr)
        record, = self.records()
        self.assertTrue(record['timedOut'])
        self.assertEqual(record['acceptance'],'not-verified')
        self.assertNotEqual(self.wrapper(direct,'task-done',self.plan,'1',self.base,'--',sys.executable,'-c','pass').returncode,0)

    @unittest.skipUnless(os.environ.get('P9_HOST_SENTINEL') and os.environ.get('P9_HOST_PORT'), 'host preflight evidence unavailable')
    def test_direct_wrapper_host_isolation(self):
        # Only a synthetic host file and controlled local listener are probed.
        direct = 'executing-plans'
        self.assertEqual(self.wrapper(direct,'task-start',self.plan,'1').returncode,0)
        code = """import errno, os, socket, sys
assert not os.path.exists(sys.argv[1])
assert [n for _,n in socket.if_nameindex()] == ['lo']
s=socket.socket(); s.settimeout(1); assert s.connect_ex(('127.0.0.1',int(sys.argv[2]))) != 0; s.close()
try:
    open('/source/.write-probe','w')
except OSError as exc:
    assert exc.errno == errno.EROFS
else:
    raise AssertionError('source writable')
open('allowed-probe','w').write('ok')
"""
        r = self.wrapper(direct,'task-done',self.plan,'1',self.base,'--',sys.executable,'-c',code,os.environ['P9_HOST_SENTINEL'],os.environ['P9_HOST_PORT'])
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual((self.repo/'allowed-probe').read_text(),'ok')
        record, = self.records()
        self.assertEqual(record['acceptance'],'not-verified')

if __name__ == '__main__':
    unittest.main(verbosity=2)
