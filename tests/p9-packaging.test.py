"""Regression checks for candidate source and ZIP modes."""
import hashlib
import importlib.util
import json
import re
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = "skills/brainstorming/scripts/start-server.sh"


def build(output, env=None, root=ROOT):
    return subprocess.run(
        [sys.executable, "-B", "packaging/build_candidate.py", "--output", str(output)],
        cwd=root, env=env, capture_output=True, text=True,
    )


class CandidatePackaging(unittest.TestCase):
    def test_candidate_version_contract(self):
        spec = importlib.util.spec_from_file_location(
            "candidate_builder", ROOT / "packaging/build_candidate.py"
        )
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        # Supported DevOrch version profile, not every valid SemVer suffix.
        cases = (
            ("0.1.0", True), ("0.1.0-rc.1", True), ("0.1.0-rc.6", True), ("0.1.0-rc.12", True),
            ("0.1.1", True), ("0.2.0", True), ("1.0.0", True), ("0.0.0", True), ("10.20.30", True),
            ("0.2.0-alpha.1", True), ("0.2.0-beta.1", True), ("0.2.0-rc.1", True),
            ("1.2.3-alpha.10", True), ("1.2.3-beta.12", True), ("1.2.3-rc.100", True),
            ("0.1.0-rc.0", False), ("0.1.0-rc.01", False), ("0.1.0-alpha.0", False), ("0.1.0-beta.01", False),
            ("0.1.0+build", False), ("1.2.3-rc.1+build.5", False), ("1.2.3-dev.1", False),
            ("1.2.3-alpha", False), ("1.2.3-ALPHA.1", False), ("1.2.3-rc.1.2", False),
            ("01.2.3", False), ("1.02.3", False), ("1.2.03", False), ("v1.2.3", False),
            ("1.2", False), ("1.2.3.4", False), ("-1.2.3", False), ("1.2.٣", False),
            ("1.2.3-rc.١", False), ("0.1.0\n", False), (" 1.2.3", False), ("", False), (None, False),
            (100, False), (True, False), ("1.2.3/../x", False), ("1.2.3-rc.1\n", False),
        )
        for version, expected in cases:
            with self.subTest(version=version):
                self.assertIs(builder.is_candidate_version(version), expected)

    def test_build_preserves_inventory_modes(self):
        inventory = json.loads((ROOT / "packaging/p9-source-inventory.json").read_bytes())
        with tempfile.TemporaryDirectory() as directory:
            result = build(Path(directory))
            self.assertEqual(result.returncode, 0, result.stderr)
            evidence = json.loads(result.stdout)
            manifest = json.loads((ROOT / "plugin.json").read_bytes())
            self.assertEqual(evidence["archive"], manifest["name"] + "-" + manifest["version"] + ".zip")
            self.assertEqual(evidence["status"], "archive-verified-only")
            self.assertIs(evidence["runtimeVerified"], False)
            self.assertIs(evidence["distributionAuthorized"], False)
            with zipfile.ZipFile(Path(directory) / evidence["archive"]) as archive:
                for entry in inventory["files"]:
                    mode = archive.getinfo(entry["path"]).external_attr >> 16
                    self.assertEqual(mode, int(entry["mode"], 8), entry["path"])

    def test_consolidated_upstream_license_texts_in_archive(self):
        with tempfile.TemporaryDirectory() as directory:
            result = build(Path(directory))
            self.assertEqual(result.returncode, 0, result.stderr)
            evidence = json.loads(result.stdout)
            with zipfile.ZipFile(Path(directory) / evidence["archive"]) as archive:
                self.assertFalse(any(p.startswith("licenses/") for p in archive.namelist()))
                self.assertEqual(archive.read("LICENSE"), (ROOT / "LICENSE").read_bytes())
                notice = archive.read("THIRD_PARTY_NOTICES.md")
                self.assertEqual(notice, (ROOT / "THIRD_PARTY_NOTICES.md").read_bytes())
                blocks = re.findall(rb"(?ms)^```text\n(MIT License\n.*?)^```[ \t]*$", notice)
                hashes = sorted(hashlib.sha1(b"blob " + str(len(block)).encode() + b"\0" + block).hexdigest()
                                for block in blocks)
                self.assertEqual(hashes, sorted([
                    "abf0390320aa14406af7a520b9b0739fdda9bf08",
                    "f1dd2c09108dde1a5f56097cee8461b3ea834499",
                ]))

    def test_rejects_incomplete_upstream_license_text(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            git_dir = subprocess.check_output(
                ["git", "rev-parse", "--absolute-git-dir"], cwd=ROOT, text=True,
            ).strip()
            # Recreate the complete checkout inputs without modifying the original.
            for name in ("skills", "packaging", "assets", "docs", "templates"):
                shutil.copytree(ROOT / name, root / name)
            for name in ("LICENSE", "plugin.json", "THIRD_PARTY_NOTICES.md"):
                shutil.copy2(ROOT / name, root / name)
            notice = root / "THIRD_PARTY_NOTICES.md"
            data = notice.read_bytes()
            changed = data.replace(b"THE SOFTWARE IS PROVIDED", b"THE SOFTWARE WAS PROVIDED", 1)
            self.assertNotEqual(changed, data)
            notice.write_bytes(changed)
            env = {**os.environ, "GIT_DIR": git_dir, "GIT_WORK_TREE": str(root)}
            result = build(root / "out", env, root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("upstream MIT license text mismatch", result.stderr)

    @unittest.skipUnless(os.name == "nt", "Windows uses the Git index")
    def test_windows_rejects_divergent_index(self):
        with tempfile.TemporaryDirectory() as directory:
            env = {**os.environ, "GIT_INDEX_FILE": str(Path(directory) / "index")}
            subprocess.run(["git", "read-tree", "HEAD"], cwd=ROOT, env=env, check=True)
            subprocess.run(
                ["git", "update-index", "--chmod=-x", "--", SCRIPT],
                cwd=ROOT, env=env, check=True,
            )
            result = build(Path(directory) / "out", env)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("candidate Git index mismatch: " + SCRIPT, result.stderr)

    def test_rejects_modified_skill_bytes(self):
        self.assert_rejects_worktree_change(
            lambda path: path.write_bytes(path.read_bytes() + b"\n"),
            "candidate source mismatch: ",
        )

    @unittest.skipIf(os.name == "nt", "POSIX uses filesystem execute bits")
    def test_posix_rejects_missing_execute_bit(self):
        self.assert_rejects_worktree_change(
            lambda path: path.chmod(path.stat().st_mode & ~stat.S_IXUSR),
            "candidate mode mismatch: ",
        )

    def assert_rejects_worktree_change(self, change, message):
        git_dir = subprocess.check_output(
            ["git", "rev-parse", "--absolute-git-dir"], cwd=ROOT, text=True,
        ).strip()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("skills", "packaging"):
                shutil.copytree(ROOT / name, root / name)
            change(root / SCRIPT)
            env = {**os.environ, "GIT_DIR": git_dir, "GIT_WORK_TREE": str(root)}
            result = build(root / "out", env, root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(message + SCRIPT, result.stderr)


if __name__ == "__main__":
    unittest.main()
