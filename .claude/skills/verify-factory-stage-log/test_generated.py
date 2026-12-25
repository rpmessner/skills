#!/usr/bin/env python3
"""Pin the committed FactoryTables.tla (sk-xr6.99).

Only check.py writes the committed file, and it writes the same bytes on every run. A mutant
run renders its broken table into its own temp folder and never touches the checkout: a killed
mutants.py (SIGKILL or SIGTERM skips `finally`) used to leave the mutated table in the tracked tree.

Run: python3 .claude/skills/verify-factory-stage-log/test_generated.py
"""
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check  # noqa: E402  (also puts the dispatch scripts on sys.path)
import mutants  # noqa: E402
import tables  # noqa: E402

GENERATED = HERE / 'FactoryTables.tla'
ROW = ('startup fallback', 'prepare')  # the row whose loss the sk-78y gate reported


class GeneratedTableTests(unittest.TestCase):
    def test_committed_table_is_what_check_writes(self):
        self.assertEqual(GENERATED.read_text(encoding='utf-8'), tables.render())

    def test_render_does_not_depend_on_row_order(self):
        before = tables.render()
        restore = mutants.drop_row(ROW)()
        try:
            self.assertNotEqual(tables.render(), before)
        finally:
            restore()
        self.assertEqual(tables.render(), before)

    def test_mutant_run_leaves_the_committed_table_alone(self):
        before = GENERATED.read_bytes()

        def put_back():
            if GENERATED.read_bytes() != before:  # only if this test damaged it
                GENERATED.write_bytes(before)
        self.addCleanup(put_back)
        restore = mutants.drop_row(ROW)()
        try:
            check.collect(show=lambda line: None)
        finally:
            restore()
        self.assertEqual(GENERATED.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
