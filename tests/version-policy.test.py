"""Focused version synchronization and archive evidence regressions."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "packaging"))
import check_version as check


class VersionPolicy(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((ROOT / "plugin.json").read_bytes())

    def test_actual_current_documents(self):
        self.assertEqual(check.check_documents(ROOT, self.manifest), self.manifest["version"])

    def test_missing_duplicate_and_stale_fields(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for path in {p for p, _ in check.FIELDS} | {"CHANGELOG.md"}:
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / path, target)
            readme = root / "README.md"
            original = readme.read_text(encoding="utf-8")
            source = "**Current source:** " + chr(96) + self.manifest["version"] + chr(96)
            for altered in (original.replace(source, "", 1),
                            original + "\n" + source + "\n",
                            original.replace(source, "**Current source:** " + chr(96) + "9.9.9" + chr(96), 1)):
                readme.write_text(altered, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "version mismatch"):
                    check.check_documents(root, self.manifest)
            readme.write_text(original, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "version mismatch"):
                check.check_documents(root, {**self.manifest, "version": "9.9.9-beta.2"})
            log = root / "CHANGELOG.md"
            log.write_text(log.read_text(encoding="utf-8") + "\n## Unreleased\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unreleased"):
                check.check_documents(root, self.manifest)

    def test_prerelease_badge_synchronization(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            old = self.manifest["version"]
            version = "2.3.4-beta.12"
            for path in {p for p, _ in check.FIELDS} | {"CHANGELOG.md"}:
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                text = (ROOT / path).read_text(encoding="utf-8")
                for field_path, pattern in check.FIELDS:
                    if field_path != path:
                        continue
                    import re
                    match = re.search(pattern, text, re.M)
                    self.assertIsNotNone(match)
                    replacement = version.replace("-", "--") if "shields" in pattern else version
                    text = text[:match.start(1)] + replacement + text[match.end(1):]
                target.write_text(text, encoding="utf-8")
            manifest = {**self.manifest, "version": version}
            self.assertEqual(check.check_documents(root, manifest), version)
            path = root / "README.md"
            text = path.read_text(encoding="utf-8").replace("v2.3.4--beta.12", "v2.3.4-beta.12", 1)
            path.write_text(text, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "version mismatch"):
                check.check_documents(root, manifest)

    def test_candidate_evidence_and_rejections(self):
        with tempfile.TemporaryDirectory() as directory:
            manifest = {"name": "devorch", "version": "2.3.4-rc.2"}
            candidate = "a" * 40
            tag = "v2.3.4-rc.2"
            archive = Path(directory) / "devorch-2.3.4-rc.2.zip"
            data = b"synthetic bytes; archive structure is separately verified by the builder"
            archive.write_bytes(data)
            evidence = {"candidate": candidate, "archive": archive.name,
                        "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
                        "skills": ["example"], "files": 3, "status": "archive-verified-only",
                        "runtimeVerified": False, "distributionAuthorized": False}
            check.check_evidence(manifest, candidate, tag, archive, evidence, ["example"], 3)
            for key, value in (("candidate", "b" * 40), ("archive", "wrong.zip"),
                               ("sha256", "0" * 64), ("bytes", 0), ("skills", []),
                               ("files", 4), ("runtimeVerified", True),
                               ("distributionAuthorized", True), ("status", "released")):
                with self.subTest(key=key), self.assertRaises(ValueError):
                    check.check_evidence(manifest, candidate, tag, archive,
                                         {**evidence, key: value}, ["example"], 3)
            with self.assertRaisesRegex(ValueError, "tag"):
                check.check_evidence(manifest, candidate, "v2.3.4", archive, evidence, ["example"], 3)
            archive.write_bytes(data + b"x")
            with self.assertRaisesRegex(ValueError, "digest"):
                check.check_evidence(manifest, candidate, tag, archive, evidence, ["example"], 3)


if __name__ == "__main__":
    unittest.main()
