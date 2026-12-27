# sk-04s.13 build report

Commit `6d721c14b3a9b16101fd7c7be230d5b51ea605f0` on `feat/sk-04s.13-stricter-steps`, reviewed against `bc0aa6f79599d966dd02cac2bf32f2a2de80a5d2`. Worktree clean; not pushed.

## Changed

- `skills/dispatch/scripts/closeout.py`: before PR and after install, run saved steps first, then current docket steps whose names were not saved. A matching name keeps the saved command, point and limit. If the current list is unreadable or the lookup fails, warn and run only the saved steps. A build without a saved steps record does not query current settings.
- `skills/dispatch/scripts/test_closeout.py`: fake-docket CLI tests for additions, changes, removals, ordering, failures, old builds, and projects with no saved settings or steps.
- `skills/dispatch/closeout.md`: one sentence explaining the order and fallback. Five of five independent lookups found the right answer; read-only Herdr sessions `t997`, `t998`, `t999`, `t99b`, `t99c` were stopped.

## Evidence

- RED: the before-PR test initially published without running the newly added step; the after-merge test caught the changed command running in addition to the saved command; the fallback test caught close-out exiting 1 on a failed docket lookup instead of continuing.
- GREEN: `cd skills/dispatch/scripts && python3 -m unittest -k step test_closeout` — 20 tests, OK. Verified the warning and saved-only fallback for docket failure, unknown command, malformed JSON, an unknown version, reported unreadable settings, an invalid list and an invalid entry. `docket check` from the main checkout returned valid with zero errors and existing record warnings.
- Final gate ran from `~/dev/utils/skills` in Herdr `t99d` with `TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.13 --gate-timeout 5400`, passing the following `--gate` arguments in order:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- Gate exit 0: `check_gate sk-04s.13: ok` and `gates feat/sk-04s.13-stricter-steps: ok`. Receipt `~/dev/utils/skills/builds/sk-04s.13/gates.json` records all eight exits as 0 at `6d721c14b3a9b16101fd7c7be230d5b51ea605f0`.

## Review notes

- **Standards — Ready.** No open findings. The saved and current readers share the same step-shape validation; the existing publish/install plans retain their step points. Launch and factory code were outside scope.
- **Spec — Ready.** Fixed the missing effect when the launch list is empty, duplicate execution on a changed command, and lookup failure aborting close-out. The CLI tests verify order, removal, both point invocations and no-copy compatibility. Other settings and retries are outside scope.
- **Risk — Ready.** Level 4 proof: the fake-docket process tests show that invalid current data cannot override the saved steps or prevent publish, and that a new valid step is used at its point. No saved-file or receipt schema changed. The actual installed docket was probed read-only for the v1 response shape; no live project settings were changed and no real publish/install was attempted. No browser check applies.

No remaining ticket work. Two notes for the coordinator: docket's current `settings show` implementation hardcodes `follows_settings` to `false`, so the reader uses the actual list plus the build's saved record, not that flag. The existing `launch.py` docstring saying close-out never reads docket is now stale; the brief puts `launch.py` off limits, so it was left unchanged.
