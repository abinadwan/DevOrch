"""Targeted readiness tests; no publication or installation."""
import sys
import unittest
import json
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


if __name__ == "__main__":
    unittest.main()
