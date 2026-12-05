"""Scoped structural checks; not behavioral verification or release authority."""
import json
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/finishing-a-development-branch"
BASE = "d687659d50a26f53d79134ab886627081fa5688d"
REFS = ("semantic-versioning", "release-planning", "release-execution",
        "monorepo-versioning", "hotfix-management")


class IntegrationReleaseStructure(unittest.TestCase):
    def test_identity_and_selective_references(self):
        source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        meta = yaml.safe_load(source.split("---", 2)[1])
        self.assertEqual(meta["name"], SKILL.name)
        self.assertIn("# Integration & Release Management", source)
        listing = yaml.safe_load((SKILL / "agents/openai.yaml").read_bytes())["interface"]
        self.assertEqual(listing["display_name"], "Integration & Release Management")
        for ref in REFS:
            with self.subTest(ref=ref):
                self.assertIn(f"](references/{ref}.md)", source)
                self.assertTrue((SKILL / f"references/{ref}.md").is_file())
        self.assertEqual(set(p.stem for p in (SKILL / "references").glob("*.md")),
                         set(REFS) | {"branch-integration"})

    def test_preserved_integration_contract(self):
        # Pin original reviewed blobs, even on a shallow CI checkout.
        import hashlib
        expected = json.loads((ROOT / "tests/fixtures/p10-integration-release-baseline.json").read_text())
        self.assertEqual(expected["baseline"], BASE)
        for path, sha in expected["blobs"].items():
            contents = (ROOT / path).read_bytes()
            if path == ".agents/plugins/marketplace.json":
                previous_pin = b"b6051974bc55ac4387ef1a1b0df1ac05eb88bbf5"
                published_pin = b"dbf1002ebf008988226162c4ff5e842e97b77345"
                catalog = json.loads(contents)
                self.assertEqual(catalog["plugins"][0]["source"]["sha"], published_pin.decode())
                self.assertEqual(contents.count(published_pin), 1)
                # The approved release pin may advance; preserve every other baseline byte.
                contents = contents.replace(published_pin, previous_pin, 1)
            self.assertEqual(hashlib.sha1(b"blob " + str(len(contents)).encode() +
                                         b"\0" + contents).hexdigest(), sha, path)

    def test_route_and_registry(self):
        route_root = ROOT / "skills/development-orchestration/references"
        catalog = json.loads((route_root / "catalog.json").read_text())
        routes = [x for x in catalog if x["name"] == SKILL.name]
        self.assertEqual(len(routes), 1)
        self.assertIn("version assessment", routes[0]["trigger"].lower())
        self.assertIn("release planning", routes[0]["trigger"].lower())
        routing = (route_root / "routing.md").read_text()
        self.assertIn(routes[0]["trigger"], routing)
        registry = json.loads((ROOT / "packaging/skill-registry.json").read_text())["skills"]
        self.assertEqual(registry, sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")))
        self.assertEqual(len(registry), 26)

    def test_independent_cases_present(self):
        fixture = json.loads((ROOT / "tests/fixtures/p10-integration-release-scenarios.json").read_text())
        self.assertEqual([c["id"] for c in fixture], [f"IR-AC{i:02}" for i in range(1, 19)])
        for case in fixture:
            self.assertTrue(case["prompt"] and case["expected"])


if __name__ == "__main__":
    unittest.main()
