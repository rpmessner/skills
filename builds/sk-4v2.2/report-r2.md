# sk-4v2.2 round 2 report

Branch `fix/sk-4v2.2-check-logs`, commits `5a66a56c` (round 1), `075fc112` (round 2). Nothing pushed.

## What changed

- `sync-main.py` now, after a real (non-dry-run) sync of a ticket checkout, adds `builds/*/gates.json` and `builds/*/gate-fail-*.log` to that checkout's `info/exclude` (path from `git rev-parse --git-path info/exclude`; missing lines only, user lines untouched, idempotent, handles a missing trailing newline). This covers docket and every other repo, not only skills. The skills `.gitignore` lines stay.
- It then calls `clear_checks.run(apply=True, quiet=True)` and prints `cleared check files: N tickets` when N > 0. Any exception in either step is printed to stderr and never fails the sync.
- `clear_checks.run` is cheap: it keeps only files whose mtime is at least 14 days old before any lookup, so a checkout with nothing old makes no docket or `gh` calls. `gh pr list` runs at most once. A failed lookup for a ticket skips that ticket (its files stay).
- `clear_checks.py --apply` still works by hand. `closeout.md` step 11 now says sync-main does both.
- Not wired into `retire`: sync-main covers it.

## Evidence

- `test_sync_main` + `test_clear_checks`: 39 tests OK. Four new sync-main tests: exclude added without touching other lines and `git status` no longer lists `builds`; sync clears an old file of a finished ticket and keeps a fresh one; dry run changes nothing; a failed lookup keeps the file and the sync succeeds.
- Gate (eight commands, run in Herdr terminal t86w from `~/dev/utils/skills` via `closeout.py gate sk-4v2.2 --gate-timeout 5400`) exited 0 at HEAD `075fc112`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

## Dry runs today (read only, nothing applied)

- skills: 0 files would clear (331 check files on disk, none 14 days old).
- docket: 0 files would clear (674 check files on disk, none 14 days old; `git status --short builds` there lists 741 entries, so the exclude from the next sync is what hides them).

The oldest files are under 14 days, so the first clearing happens after the first day files turn 14 old and a ticket qualifies.

## Review

- Standards: separate small function in sync-main, no shared abstraction; Python 3.9 safe; edits via the same exclude logic as `launch.py`.
- Spec: both gaps covered; docket not touched. Exclusion applies only when sync-main manages records (`not code`) and not on `--dry-run`.
- Risk: the broad `except Exception` in sync-main is deliberate (housekeeping must not fail a merge sync). Siblings PR 384 (`managed()`) and sk-04s.6/PR 386 (`closeout.py`) touch other lines; I expect a clean merge but did not test it.

## For the user

- docket `gate_carry.rs` still needs a `gates.json` exclusion; you said you would file it.
- Existing tracked check files in history stay, by design.
