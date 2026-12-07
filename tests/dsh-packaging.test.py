#!/usr/bin/env python3
"""Exercise the verifier CLI with independent, in-memory archive fixtures."""
from contextlib import redirect_stderr, redirect_stdout
import gzip
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "packaging"))
import verify_dsh as VERIFIER


SOURCE = "a" * 40
UNAPPROVED_SOURCE = "b" * 40
APPROVED_PIN = json.dumps({"schemaVersion": 1, "sourceCommit": SOURCE}).encode()
ICON = "assets/composer-icon.png"
TRIAGE = "skills/triage/SKILL.md"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def pack(files, *, member_edit=None, ordered=None, filename="", tail=b""):
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for path in ordered if ordered is not None else sorted(files):
            data = files[path]
            member = tarfile.TarInfo("package/" + path)
            member.mode = 0o644
            member.size = len(data)
            if member_edit:
                member_edit(path, member)
            tar.addfile(member, io.BytesIO(data))
    compressed = io.BytesIO()
    with gzip.GzipFile(filename=filename, fileobj=compressed, mode="wb", mtime=0) as stream:
        stream.write(raw.getvalue() + tail)
    archive = compressed.getvalue()
    inventory = {
        "archiveSha256": sha256(archive), "archiveSize": len(archive),
        "entries": [{"path": path, "mode": 0o644, "size": len(data), "sha256": sha256(data)}
                    for path, data in sorted(files.items())],
    }
    return archive, inventory


class VerifierTests(unittest.TestCase):
    def setUp(self):
        self.files = {
            ICON: (ROOT / ICON).read_bytes(),
            "cordis.patch.yml": (ROOT / "cordis.patch.yml").read_bytes(),
            "dsh/adapter.mjs": b"// synthetic adapter\n",
            TRIAGE: b"---\nname: triage\ndisable-model-invocation: true\n---\n",
            **{f"skills/fixture-{i}/SKILL.md": b"synthetic\n" for i in range(25)},
        }
        self.manifest = {
            "name": "devorch", "version": "0.2.0", "private": True,
            "engines": {"dsh": "0.2.2-rc.5"},
            "dsh": {"bundle": {"patch": "./cordis.patch.yml"}},
            "exports": {"./icon": "./" + ICON}, "icon": "./" + ICON,
        }

    def payload(self, **kwargs):
        files = dict(self.files)
        files.setdefault("dsh/skills-integrity.json", json.dumps({
            path.removeprefix("skills/"): sha256(data)
            for path, data in files.items() if path.startswith("skills/")
        }).encode())
        manifest = {"files": sorted(files), **self.manifest}
        files["package.json"] = json.dumps(manifest).encode("utf-8")
        archive, inventory = pack(files, **kwargs)
        return archive, {**inventory, "sourceCommit": SOURCE, "version": self.manifest["version"]}

    def check_cli(self, archive, inventory, failure=None, *, source_version="0.2.0",
                  source=None, pin=APPROVED_PIN, expected_reads=None):
        stdout, stderr = io.StringIO(), io.StringIO()
        args = ["verify_dsh.py", "candidate.tgz", "inventory.json"]
        if source is not None:
            args += ["--source", source]
        git_outputs = {("show", "HEAD:packaging/p9-source-inventory.json"): pin}
        for commit in (SOURCE, UNAPPROVED_SOURCE):
            git_outputs["rev-parse", "--verify", commit + "^{commit}"] = commit.encode()
            git_outputs["show", commit + ":plugin.json"] = json.dumps(
                {"name": "devorch", "version": source_version}).encode()

        def git_output(cmd, **_):
            output = git_outputs[tuple(cmd[2:])]
            if output is None:
                raise subprocess.CalledProcessError(128, cmd)
            return output

        with (patch("sys.argv", args),
              patch.object(subprocess, "check_output", side_effect=git_output),
              patch.object(Path, "read_bytes", side_effect=[json.dumps(inventory).encode(), archive]) as read_bytes,
              redirect_stdout(stdout), redirect_stderr(stderr)):
            if failure is None:
                VERIFIER.main()
                self.assertIn("26 skills", stdout.getvalue())
            else:
                with self.assertRaises(SystemExit) as raised:
                    VERIFIER.main()
                self.assertEqual(raised.exception.code, 1)
                self.assertIn(failure, stderr.getvalue())
            if expected_reads is not None:
                self.assertEqual(read_bytes.call_count, expected_reads)

    def test_valid_archive(self):
        self.check_cli(*self.payload())

    def test_valid_archive_at_new_source_versions(self):
        for version in ("0.3.0-alpha.1", "0.3.0"):
            with self.subTest(version=version):
                self.manifest["version"] = version
                self.check_cli(*self.payload(), source_version=version)

    def test_archive_version_must_match_approved_source(self):
        self.manifest["version"] = "0.3.0"
        archive, inventory = self.payload()
        self.check_cli(archive, {**inventory, "version": "0.2.0"}, "archive version does not match")
        self.check_cli(archive, inventory, "inventory version does not match")

    def test_invalid_canonical_version(self):
        for version in ("0.3.0-alpha.0", "0.3.0+build.1", "0.03.0"):
            with self.subTest(version=version):
                self.manifest["version"] = version
                self.check_cli(*self.payload(), "invalid canonical version", source_version=version)

    def test_inventory_source_must_match_approved_source(self):
        archive, inventory = self.payload()
        self.check_cli(archive, {**inventory, "sourceCommit": UNAPPROVED_SOURCE},
                       "inventory source does not match", source=SOURCE, expected_reads=1)

    def test_explicit_approved_source(self):
        self.check_cli(*self.payload(), source=SOURCE)

    def test_unapproved_explicit_source_with_matching_inventory(self):
        archive, inventory = self.payload()
        self.check_cli(archive, {**inventory, "sourceCommit": UNAPPROVED_SOURCE},
                       "explicit source does not match", source=UNAPPROVED_SOURCE, expected_reads=0)

    def test_invalid_explicit_source(self):
        for source in ("", "HEAD", SOURCE[:12]):
            with self.subTest(source=source):
                self.check_cli(*self.payload(), "explicit source does not match", source=source, expected_reads=0)

    def test_missing_or_invalid_approved_source(self):
        for source in (None, SOURCE):
            for pin in (None, b"{}", b'{"schemaVersion": 1, "sourceCommit": "HEAD"}',
                        json.dumps({"schemaVersion": 2, "sourceCommit": SOURCE}).encode(),
                        json.dumps({"schemaVersion": True, "sourceCommit": SOURCE}).encode()):
                with self.subTest(source=source, pin=pin):
                    self.check_cli(*self.payload(), "DSH archive verification failed:",
                                   source=source, pin=pin, expected_reads=0)

    def test_hash_and_member_order(self):
        archive, inventory = self.payload()
        self.check_cli(archive[:-1] + bytes([archive[-1] ^ 0xFF]), inventory, "sha256 mismatch")
        inventory["entries"].reverse()
        self.check_cli(archive, inventory, "entries must be sorted by path")
        self.check_cli(*self.payload(ordered=[e["path"] for e in inventory["entries"]]),
                       "order/name mismatch")

    def test_content_with_recomputed_archive_identity(self):
        archive, inventory = self.payload()
        inventory["entries"][0]["sha256"] = "0" * 64
        self.check_cli(archive, inventory, "tar content mismatch")

    def test_gzip_header_and_tar_tail_with_recomputed_inventory(self):
        self.check_cli(*self.payload(filename="embedded.tar"), "must not contain a filename")
        self.check_cli(*self.payload(tail=b"x" * 512), "invalid tar end markers")
        archive, inventory = self.payload()
        archive = archive[:4] + b"\x01\x00\x00\x00" + archive[8:]
        self.check_cli(archive, {**inventory, "archiveSha256": sha256(archive)}, "gzip mtime")

    def test_member_types_and_metadata(self):
        for key, value, error in (("type", tarfile.SYMTYPE, "regular tar header"),
                                  ("uid", 1, "noncanonical tar metadata"),
                                  ("mtime", 1, "noncanonical tar metadata"),
                                  ("mode", 0o755, "tar mode mismatch")):
            with self.subTest(key=key):
                def edit(path, member):
                    if path == "cordis.patch.yml":
                        setattr(member, key, value)
                self.check_cli(*self.payload(member_edit=edit), error)

    def test_unsafe_and_colliding_paths(self):
        for path, error in (("../outside", "unsafe inventory path"),
                            ("ASSETS/another-file", "colliding inventory path"),
                            ("cordis.patch.yml/another-file", "colliding inventory path")):
            with self.subTest(path=path):
                self.files[path] = b"synthetic\n"
                self.check_cli(*self.payload(), error)
                del self.files[path]

    def test_unexpected_manifest_fields(self):
        for key, value, error in (("name", "other-package", "invalid DSH package identity"),
                                  ("private", False, "invalid DSH package identity"),
                                  ("engines", {"dsh": "^0.2.2-rc.5"}, "engines.dsh"),
                                  ("files", ["skills/"], "files must exactly list"),
                                  ("dependencies", {"unexpected": "1.0.0"}, "dependencies and scripts"),
                                  ("scripts", {}, "scripts must be absent"),
                                  ("exports", {".": "./cordis.patch.yml"}, "unexpected package exports")):
            with self.subTest(key=key):
                original = self.manifest.copy()
                self.manifest[key] = value
                self.check_cli(*self.payload(), error)
                self.manifest = original

    def test_missing_skill_and_tampered_triage(self):
        path = "skills/fixture-0/SKILL.md"
        data = self.files.pop(path)
        self.check_cli(*self.payload(), "exactly 26 skill entrypoints")
        self.files[path] = data
        self.files[TRIAGE] = self.files[TRIAGE].replace(b"true", b'"true"')
        self.check_cli(*self.payload(), "expected disable-model-invocation: true")

    def test_patch_and_skill_map(self):
        patch_data = self.files["cordis.patch.yml"]
        self.files["cordis.patch.yml"] = patch_data.replace(b"config: {}", b"config: {unexpected: 1}")
        self.check_cli(*self.payload(), "unexpected DSH patch content")
        self.files["cordis.patch.yml"] = patch_data
        self.files["dsh/skills-integrity.json"] = b"{}"
        self.check_cli(*self.payload(), "adapter skill integrity map does not match")

    def test_invalid_png_despite_inventory_match(self):
        data = self.files[ICON]
        self.files[ICON] = data[:50] + bytes([data[50] ^ 0xFF]) + data[51:]
        self.check_cli(*self.payload(), "bad PNG chunk CRC")


if __name__ == "__main__":
    unittest.main()
