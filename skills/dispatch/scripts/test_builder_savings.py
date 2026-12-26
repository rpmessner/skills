"""Builders batch reads and checks, start from named line ranges, and send long output to a file."""
from pathlib import Path
import unittest


class BuilderSavingsTest(unittest.TestCase):
    def test_standing_rules_name_the_three_savings(self):
        root = Path(__file__).parents[3]
        worker = (root / "factory/workers/builder/worker.md").read_text()
        rules = worker.split("## Standing rules", 1)[1].split("## Required skills", 1)[0]
        for required in ["Batch steps", "independent reads, searches and checks",
                         "Start from the files and line ranges under Read first",
                         "Send long command output to a file", "read only the end",
                         "Check the exit code itself"]:
            self.assertIn(required, rules)


if __name__ == "__main__":
    unittest.main()
