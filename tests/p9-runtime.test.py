#!/usr/bin/env python3
"""P9 scoped executable tests using only synthetic private fixtures."""
import base64
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "skills"
HELPER = S / "subagent-driven-development/scripts/workspace.py"
PREVIEW = S / "brainstorming/scripts/server.cjs"

def run(*args, cwd=None, env=None):
    return subprocess.run([str(x) for x in args], cwd=cwd, env=env,
                          capture_output=True, text=True, timeout=30)

def git(cwd, *args):
    r = run("git", *args, cwd=cwd)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()

class P9Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.repo = self.root / "repo"
        self.repo.mkdir()
        git(self.repo, "init", "-q")
        git(self.repo, "config", "user.name", "Synthetic")
        git(self.repo, "config", "user.email", "synthetic@example.invalid")
        self.plan = self.repo / "plan.md"
        self.plan.write_text("### Task 1: First\nFirst body\n#### Task 1a: Child\nChild body\n### Task 2: Second\nSecond body\n")
        git(self.repo, "add", "plan.md")
        git(self.repo, "commit", "-qm", "fixture")
        self.base = git(self.repo, "rev-parse", "HEAD")
        self.state = self.root / "state"
        self.state.mkdir(mode=0o700)
        self.env = dict(os.environ, TASK_WORKSPACE=str(self.state))
    def tearDown(self):
        self.tmp.cleanup()
    def helper(self, action, *args, env=None):
        return run(sys.executable, HELPER, action, *args, cwd=self.repo, env=env or self.env)
    def test_task_id_rejected_before_write(self):
        self.assertNotEqual(self.helper("brief", self.plan, "../invalid").returncode, 0)
        self.assertEqual(list(self.state.iterdir()), [])
    def test_private_artifacts_and_subtask(self):
        r = self.helper("brief", self.plan, "1")
        self.assertEqual(r.returncode, 0, r.stderr)
        p = self.state / "task-1-brief.md"
        self.assertIn("Child body", p.read_text())
        self.assertNotIn("Second body", p.read_text())
        self.assertEqual(p.stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.helper("brief", self.plan, "1").returncode, 0)
        self.assertFalse((self.repo / ".superpowers").exists())
        self.assertFalse((self.repo / ".gitignore").exists())
    def test_project_local_private_workspace(self):
        p = self.repo / "work"
        p.mkdir(mode=0o700)
        self.assertEqual(self.helper("brief", self.plan, "1", env=dict(self.env, TASK_WORKSPACE=str(p))).returncode, 0)
        self.assertTrue((p / "task-1-brief.md").is_file())
    def test_missing_workspace_refused(self):
        e = self.env.copy()
        e.pop("TASK_WORKSPACE")
        self.assertNotEqual(self.helper("workspace", self.plan, env=e).returncode, 0)
        self.assertEqual(list(self.state.iterdir()), [])
    def test_unsafe_workspace_and_unowned_state(self):
        self.state.chmod(0o755)
        self.assertNotEqual(self.helper("workspace", self.plan).returncode, 0)
        self.state.chmod(0o700)
        (self.state / "existing.txt").write_text("preserve")
        self.assertNotEqual(self.helper("workspace", self.plan).returncode, 0)
        self.assertEqual((self.state / "existing.txt").read_text(), "preserve")
    def test_output_and_symlink_refusal(self):
        outside = self.root / "existing.md"
        outside.write_text("preserve")
        self.assertNotEqual(self.helper("brief", self.plan, "1", outside).returncode, 0)
        self.assertEqual(self.helper("workspace", self.plan).returncode, 0)
        (self.state / "task-1-brief.md").symlink_to(outside)
        self.assertNotEqual(self.helper("brief", self.plan, "1").returncode, 0)
        self.assertEqual(outside.read_text(), "preserve")
    def test_existing_artifact_conflict_and_plan_owner(self):
        self.assertEqual(self.helper("brief", self.plan, "1").returncode, 0)
        p = self.state / "task-1-brief.md"
        original = p.read_bytes()
        self.plan.write_text("### Task 1: Changed\n")
        self.assertNotEqual(self.helper("brief", self.plan, "1").returncode, 0)
        self.assertEqual(p.read_bytes(), original)
        other = self.repo / "other.md"
        other.write_text("### Task 1: Other\n")
        self.assertNotEqual(self.helper("workspace", other).returncode, 0)
    def test_unclosed_fence_no_write(self):
        self.plan.write_text("### Task 1: First\n" + chr(96)*3 + "\n### Task 2: Hidden\n")
        self.assertNotEqual(self.helper("brief", self.plan, "1").returncode, 0)
        self.assertEqual(list(self.state.iterdir()), [])
    def test_review_scoped_range(self):
        self.plan.write_text("### Task 1: Changed\n")
        git(self.repo, "add", "plan.md")
        git(self.repo, "commit", "-qm", "change")
        head = git(self.repo, "rev-parse", "HEAD")
        self.assertNotEqual(self.helper("review", self.plan, head, self.base, "--", "plan.md").returncode, 0)
        r = self.helper("review", self.plan, self.base, head, "--", "plan.md")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("+### Task 1: Changed", (self.state / ("review-" + self.base + ".." + head + ".diff")).read_text())
    def test_no_raw_log_or_false_completion(self):
        self.assertEqual(self.helper("start", self.plan, "1").returncode, 0)
        secret = "SYNTHETIC_SECRET_NOT_TO_BE_RECORDED"
        r = self.helper("done", self.plan, "1", self.base, "--", sys.executable, "-c",
                        "import sys; print(sys.argv[1]); sys.exit(7)", secret)
        self.assertEqual(r.returncode, 7, r.stderr)
        self.assertNotIn(secret, r.stdout + r.stderr)
        evidence = list(self.state.glob("task-1-test-*.json"))
        self.assertEqual(len(evidence), 1)
        record = json.loads(evidence[0].read_text())
        self.assertEqual(record["exitCode"], 7)
        self.assertEqual(record["acceptance"], "not-verified")
        self.assertFalse(any(secret.encode() in p.read_bytes() for p in self.state.iterdir()))
        r = self.helper("done", self.plan, "1", self.base, "--", sys.executable, "-c", "pass")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(len(list(self.state.glob("task-1-test-*.json"))), 2)
    def test_preview(self):
        directory = self.root / "preview"
        directory.mkdir(mode=0o700)
        p = directory / "preview.html"
        p.write_text("<h1>Synthetic preview</h1>")
        p.chmod(0o600)
        child = subprocess.Popen(["node", str(PREVIEW), "--directory", str(directory)],
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            # CI step has a hard timeout; only synthetic local service.
            import select
            self.assertTrue(select.select([child.stdout], [], [], 10)[0], "preview start timeout")
            url = urlsplit(json.loads(child.stdout.readline())["url"])
            self.assertEqual(url.hostname, "127.0.0.1")
            def request(route, method="GET", host=None):
                conn = http.client.HTTPConnection(url.hostname, url.port, timeout=5)
                try:
                    conn.request(method, route, headers={} if host is None else {"Host": host})
                    res = conn.getresponse()
                    return res.status, dict(res.getheaders()), res.read()
                finally:
                    conn.close()
            self.assertEqual(request("/")[0], 403)
            self.assertEqual(request(url.path, "POST")[0], 403)
            self.assertEqual(request(url.path, host="example.invalid")[0], 403)
            self.assertEqual(request(url.path + "../secret")[0], 403)
            status, headers, body = request(url.path)
            self.assertEqual(status, 200)
            self.assertIn(b"Synthetic preview", body)
            self.assertIn(b'iframe sandbox=""', body)
            self.assertIn("connect-src 'none'", headers["Content-Security-Policy"])
            self.assertEqual(headers["Referrer-Policy"], "no-referrer")
            logo = (ROOT / "assets/avatar.png").read_bytes()
            self.assertIn(b"data:image/png;base64," + base64.b64encode(logo), body)
            for unsafe in ('<a href="https://example.invalid/">Link</a>',
                           '<meta http-equiv="refresh" content="0;url=https://example.invalid/">',
                           '<svg><a href="https://example.invalid/">Link</a></svg>'):
                p.write_text(unsafe)
                rejected, _, rejected_body = request(url.path)
                self.assertEqual(rejected, 400)
                self.assertNotIn(b"iframe", rejected_body)
            p.write_text("<h1>Updated preview</h1>")
            self.assertEqual(request(url.path)[0], 200)
            self.assertIn(b"Updated preview", request(url.path)[2])
            p.unlink()
            p.symlink_to(self.plan)
            self.assertEqual(request(url.path)[0], 400)
            self.assertEqual(len(list(directory.iterdir())), 1)
        finally:
            child.terminate()
            child.communicate(timeout=10)
    def test_preview_input_policy(self):
        r = run("node", "--test", ROOT / "tests/p9-preview-policy.test.cjs")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
    def test_preview_legacy_flags_refused(self):
        r = run("node", PREVIEW, "--host", "0.0.0.0")
        self.assertNotEqual(r.returncode, 0)
        marker = self.root / "preserve"
        marker.mkdir()
        (marker / "file").write_text("keep")
        stop = run("bash", PREVIEW.with_name("stop-server.sh"), marker)
        self.assertNotEqual(stop.returncode, 0)
        self.assertEqual((marker / "file").read_text(), "keep")
    def test_pollution_scoped_failures(self):
        fixture = self.root / "fixture"
        fixture.mkdir()
        (fixture / "package.json").write_text(json.dumps({"scripts":{"test":"node test.cjs"}}))
        test = fixture / "test.cjs"
        test.write_text("process.exit(4)")
        helper = S / "systematic-debugging/find-polluter.sh"
        def check(target, name):
            return run("bash", helper, "--fixture", fixture, target, name)
        self.assertEqual(check("new-file", "test.cjs").returncode, 2)
        self.assertNotEqual(check("../outside", "test.cjs").returncode, 0)
        test.write_text("require('fs').writeFileSync('new-file','synthetic')")
        self.assertEqual(check("new-file", "test.cjs").returncode, 1)
        self.assertTrue((fixture / "new-file").is_file())
    def test_retired_graph_renderer_absent(self):
        # Scope: approved retirement, not a claim that the removed renderer works.
        self.assertFalse((S / "writing-skills/render-graphs.js").exists())
        self.assertFalse((S / "writing-skills/references/graphviz-conventions.dot").exists())
        references = S / "writing-skills"
        for markdown in references.rglob("*.md"):
            text = markdown.read_text(encoding="utf-8")
            self.assertNotIn("render-graphs.js", text, str(markdown))
            self.assertNotIn("graphviz-conventions.dot", text, str(markdown))
        self.assertTrue((references / "references/flowcharts.md").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
