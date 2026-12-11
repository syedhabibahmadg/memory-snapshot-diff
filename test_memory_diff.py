import subprocess
import sys
import unittest
from pathlib import Path
from memory_diff import compare


class SnapshotTests(unittest.TestCase):
    def test_added_removed_changed(self):
        self.assertEqual(compare({"a": 1, "b": 2}, {"a": 3, "c": 4}),
                         {"added": ["c"], "removed": ["b"], "changed": ["a"]})

    def test_nested_key_order(self):
        self.assertEqual(compare({"a": {"x": 1, "y": 2}},
                                 {"a": {"y": 2, "x": 1}})["changed"], [])

    def test_check_exit(self):
        result = subprocess.run(
            [sys.executable, "memory_diff.py", "before.json", "after.json", "--check"],
            cwd=Path(__file__).parent, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn(b'"theme"', result.stdout)
