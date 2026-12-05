"""Targeted readiness tests; no publication or installation."""
import sys
import unittest
import json
import subprocess
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "packaging"))
from build_candidate import validate_skill_registry


class RegistryTests(unittest.TestCase):
    def check(self, actual, approved):
        validate_skill_registry(actual, json.dumps({"schemaVersion": 1, "skills": approved}))

    def test_dynamic_count(self):
        for count in (26, 27, 32):
            names = sorted("skill-" + str(i) for i in range(count))
            self.check(names, names)

    def test_reject_mismatch(self):
        for actual, approved in [(["a"], ["a", "b"]), (["a", "b"], ["a"]),
                                 (["a", "a"], ["a"]), (["a"], ["a", "a"]),
                                 (["b"], ["a"]), ([], [])]:
            with self.subTest(actual=actual, approved=approved):
                with self.assertRaises(ValueError):
                    self.check(actual, approved)


class InventoryTests(unittest.TestCase):
    def test_current_tree_is_deterministic_and_matches_pinned_inventory(self):
        root = Path(__file__).resolve().parents[1]
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
        command = [sys.executable, "-B", "packaging/generate_inventory.py", "--commit", head]
        first = subprocess.check_output(command, cwd=root)
        second = subprocess.check_output(command, cwd=root)
        self.assertEqual(first, second)
        proposed = json.loads(first)
        pinned = json.loads((root / "packaging/p9-source-inventory.json").read_bytes())
        self.assertEqual(proposed["sourceCommit"], head)
        self.assertEqual(proposed["files"], sorted(pinned["files"], key=lambda entry: entry["path"]))

    def test_rejects_non_commit_ref(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run([sys.executable, "-B", "packaging/generate_inventory.py",
                                 "--commit", "HEAD"], cwd=root, capture_output=True)
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
