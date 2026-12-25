"""The merge-approval model must not touch a real disk: a real fsync stalled its check past 30 minutes."""
import importlib.util
import os
from pathlib import Path
import sys
import unittest

WORLD = Path(__file__).resolve().parents[1] / '.claude/skills/verify-merge-approval/world.py'


def load_world():
    spec = importlib.util.spec_from_file_location('merge_approval_world', WORLD)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class PatchedSync(unittest.TestCase):
    def test_fsync_is_not_real_while_a_guard_runs_and_is_restored_after(self):
        world = load_world()
        real, calls = os.fsync, []
        os.fsync = lambda fd: calls.append(fd)  # stands in for a disk that blocks
        try:
            with world.Patched():
                os.fsync(0)
                self.assertEqual(calls, [], 'fsync reached the disk under the model')
            os.fsync(0)
            self.assertEqual(calls, [0], 'fsync not restored on exit')
        finally:
            os.fsync = real


if __name__ == '__main__':
    unittest.main()
