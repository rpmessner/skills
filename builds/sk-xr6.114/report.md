# sk-xr6.114 report

## What changed
Commit `1e0c692c` on `fix/sk-xr6.114-trial-vartmp` (one commit; both files were staged together, so the planned second commit was empty).

- `skills/dispatch/scripts/closeout.py`: new `scratch_parent()` helper. Order: an explicit non-empty `TMPDIR` wins; otherwise `/var/tmp` when it is a writable directory; otherwise `None`, which means tempfile's default. `trial_tree()` uses `tempfile.TemporaryDirectory(dir=scratch_parent())` and `records_tree()` uses `tempfile.mkdtemp(prefix='closeout-', dir=scratch_parent())`. Nothing else changed. Small temp files (PR bodies, snapshots, findings) still use the default tempdir.
- `skills/dispatch/scripts/test_closeout.py`: new `ScratchParentTest` with four tests: unset TMPDIR uses `/var/tmp`; empty TMPDIR counts as unset; explicit TMPDIR wins; missing `/var/tmp` falls back to `None`.
- `skills/dispatch/closeout.md`: not changed. It has no TMPDIR advice to drop.

Default on this machine, checked by calling the helper: with TMPDIR unset it returns `/var/tmp`; with `TMPDIR=/var/tmp/x` it returns `/var/tmp/x`.

## Evidence
- `python3 -m unittest test_closeout.ScratchParentTest -v` (from `skills/dispatch/scripts`): 4 tests, OK.
- Gate run 1 at HEAD `1e0c692c`: gates 1–4 and the first test suite passed their checks, then gate 5 failed on one test (see Open).
- Gate run 2 at the same HEAD, same command list: all 8 gates exit 0. `closeout.py` recorded them in `builds/sk-xr6.114/gates.json`, tip `1e0c692c6a049b0a2ef014c0dd843097d89586a1`, base `06ffe736`.

Recorded gate commands, in order (run from `~/dev/utils/skills`; the launch script is `/tmp/claude-1000/s/282173903493/scratchpad/xr6-gate.sh`, with no TMPDIR override):
1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Run 1's gate 5 log: `Ran 1326 tests in 898.5s across 29 modules`, with the one failure above. Run 2's log shows only `gates fix/sk-xr6.114-trial-vartmp: ok`; its per-gate timings are in `gates.json`.

## Review notes
- **Standards:** the helper is one function, has a docstring, and takes `env` and `var_tmp` as parameters so tests call it directly. Both callers changed by one argument. Diff is 14 lines in `closeout.py` and 23 in the test file.
- **Spec:** the three folder cases are tested (TMPDIR unset, TMPDIR set, `/var/tmp` missing). Both `trial_tree` and `records_tree` use the helper. Unwritable `/var/tmp` is not tested: the sandbox runs as root, so `os.access` always passes there. The code path exists, but the test does not cover it.
- **Risk:** no persistence, wire-format, public API, or concurrency change. The records worktree now lives under `/var/tmp`. Nothing in the repo sweeps or assumes a `/tmp` location for `closeout-*` checkouts (grep of `skills/dispatch/scripts` and `scripts`).
- No Critical or Important findings open.

## Open
- **Flaky test, not caused by this change:** `test_closeout.CloseoutTest.test_review_survives_failed_push_until_next_round` failed once in gate run 1 (`0 != 4` on `go-state.py`'s exit code). It passed alone at HEAD (9.8s) and in gate run 2. The likely cause is `go-state.py`'s `report_newer_than_brief()`: it compares `st_mtime_ns` of the report and brief with `>`. The test writes the brief and report in quick succession, so timestamps can tie under load. I have not confirmed this against the base commit, and I did not change go-state (out of scope). A follow-up ticket is worth filing if it recurs.
- Out of scope, noticed: `skills/dispatch/scripts/go-state.py` line 515 has `TMP = Path('/tmp')`. Sibling sk-xr6.113 owns it.
- The main checkout `~/dev/utils/skills` had other sessions' uncommitted changes (`.claude/settings.json`, several `builds/*/loop.md`). The gate ran there as the brief specifies. I did not touch those files.

## Remaining work
None for sk-xr6.114 beyond coordinator publication.
