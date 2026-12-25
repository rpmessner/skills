# sk-xr6.95 round 3 report

## What changed
- Main was already merged into the branch (`612cabf2`, main at `afbb56ef`, with sk-xr6.101's `--gate-timeout` for `regate` and the early regate both kept). No conflicts remain.
- **Cause of the `verify-merge-approval/check.py` "hang": disk fsync, not a lock.** The check writes `builds/t-1/loop.md` through `loop_record._append_approval`, which calls `os.fsync`, thousands of times, in a `tempfile.TemporaryDirectory`.
  - The gate runs use `TMPDIR=/var/tmp`, which is on the real disk and was busy (I/O pressure `some avg10≈5`).
  - Direct runs used `/tmp`, which is tmpfs, so fsync was free. That is why the same check took 70 to 165 s directly.
  - The branch's extra world states (`main_moved`, a new action) multiplied the writes. The supervisor, locks and `pass_fds` were not involved.
  - Reproduced with `closeout.py gate sk-xr6.95 --gate-timeout 900 --gate 'python3 .claude/skills/verify-merge-approval/check.py'` and `TMPDIR=/var/tmp`. After 13 minutes the process was in state D (`folio_wait_bit`), with fd 3 open on `/var/tmp/tmp…/builds/t-1/loop.md`. I killed it by PID; the gate returned exit 1 at 808 s.
- **Fix** (`56d33325`): `world.Patched` now makes `os.fsync` a no-op while a guard runs, and restores it on exit. The model owns no disk.
  - Test: `scripts/test_verify_merge_approval_world.py` puts a blocking fsync stand-in in place and asserts it is not called inside `Patched` and is restored after. It fails without the fix.
  - Direct run under `TMPDIR=/var/tmp` now takes 220 s.

## How long the check takes
- Under `closeout.py gate … --gate-timeout 5400` with `TMPDIR=/var/tmp`, `verify-merge-approval/check.py` took **191 s**. That is from the end of the previous gate to its own end, per the `gates.json` receipt times. The 5400 s timeout was not close.
- Total for all eight gates: 1334 s.

## Evidence
- Final command (run as `(cd ~/dev/utils/skills && XDG_STATE_HOME=<empty scratch dir> TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.95 --gate-timeout 5400 --gate …)`), eight `--gate` flags in this order:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- Result: `gates feat/sk-xr6.95-early-regate: ok`, passing HEAD `56d3332530c93fd4aa6a49be969fc0c81ef31da4`. The receipt's base is main `cc2ed24e`.
- The receipt's base is `cc2ed24e`, which is newer than the merged `afbb56ef` (sk-nrc, PR 366, landed since). The branch has not merged it, so the coordinator needs a tip merge before approval.

## Gate environment problem (not caused by this branch)
Two earlier gate runs failed on about 90 tests in `test_closeout.py` ("`pi --list-models` returned non-zero"). They fail identically on main `cc2ed24e` and at the brief's base `4b67e32c`.
- The tests' env sets `HOME`, `XDG_CONFIG_HOME` and `XDG_DATA_HOME` but not `XDG_STATE_HOME`. My shell exports the real one, so the real `~/.local/state/dispatch/limited.json` (today's 429 and quota marks for several models) leaks in.
- That sends `launch.py` through `fallback.catalog()`, which runs `pi --list-models` with no provider, and the test's fake `pi` crashes on `args[1]`.
- The sibling build sk-xr6.103-xdg-state already adds `XDG_STATE_HOME` to that env in `test_closeout.py`. I did not duplicate it, to avoid a merge conflict. I ran the gate with `XDG_STATE_HOME` pointed at an empty scratch directory instead.
- Until sk-xr6.103 merges, any gate run on this machine with real limit marks fails the same way.

## Review notes
- Standards: the change is one function in the model plus one test, with no extra abstraction. Fine.
- Spec: the brief asked for a fix with a failing test and the eight gates rerun. Both done. The earlier tests for regate-before-approve and for an old receipt becoming unusable are unchanged and pass.
- Risk: `Patched` only affects the check's own process while the model runs. The real guards run unchanged and keep their fsync outside the check. Nothing else uses `Patched`.
- Unverified: whether a busier disk than today's could still slow the check. The model now does no disk syncs, so it should not.

## Remaining
- Coordinator: tip-merge main `cc2ed24e`, then regate, then push and open or update PR 359.
- Terminals I started (all exited except none live): `x95-time`, `x95-time2`, `x95-gate`, `x95-gate2`, `x95-gate3` (t80x, t80y, t818, t81f, t81n).

Commits on this round: `56d33325` (fix).
