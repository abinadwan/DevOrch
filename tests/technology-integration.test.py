#!/usr/bin/env python3
"""Targeted integration regression: first-party technology skills in the private candidate."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "build_candidate", ROOT / "packaging/build_candidate.py"
)
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


class TechnologyIntegrationTests(unittest.TestCase):
    def setUp(self):
        candidate = builder.git("rev-parse", "HEAD").decode("ascii").strip()
        self.files, self.manifest, self.names, _ = builder.collect(candidate)

    def test_candidate_contains_both_skills_and_shared_profile(self):
        files, manifest, names = self.files, self.manifest, self.names
        self.assertEqual(len(names), 26)
        for skill in names:
            for asset in ("agents/openai.yaml", "assets/icon.svg", "assets/icon.png"):
                self.assertIn(f"skills/{skill}/{asset}", files)
        for name in ("technology-selection", "technology-intelligence"):
            self.assertIn(name, names)
            self.assertIn(f"skills/{name}/SKILL.md", files)
        self.assertIn("skills/technology-intelligence/references/technology-profiles.md", files)
        self.assertIn("26 scoped engineering skills",
                      manifest["extensions"]["com.openai"]["interface"]["longDescription"])

    def test_routes_match_catalog_and_resolve(self):
        files = self.files
        root = "skills/development-orchestration/references/"
        catalog = json.loads(files[root + "catalog.json"])
        names = [entry["name"] for entry in catalog]
        self.assertEqual(len(names), len(set(names)))
        expected = ["brainstorming", "technology-selection", "technology-intelligence"]
        start = names.index(expected[0])
        self.assertEqual(names[start:start + len(expected)], expected)
        self.assertLess(names.index("technology-intelligence"), names.index("writing-plans"))
        routing = files[root + "routing.md"].decode("utf-8")
        for name in expected[1:]:
            path = f"skills/{name}/SKILL.md"
            self.assertEqual(catalog[names.index(name)]["path"], path)
            self.assertIn(path, files)
            self.assertIn(f"[{name}](../../{name}/SKILL.md)", routing)
        self.assertIn("explicit approval", routing)
        self.assertIn("unapproved choices pending", routing)
        self.assertIn("authorized unaffected work", routing)


if __name__ == "__main__":
    unittest.main()
