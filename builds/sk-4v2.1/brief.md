# Brief: sk-4v2.1

## This build
- Ticket: sk-4v2.1
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-4v2.1-tilde-records on fix/sk-4v2.1-tilde-records
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-4v2.1-tilde-records
- Base: eb49bd1d00405173448184db14351dffc64a380a
- Report: ~/dev/utils/skills/builds/sk-4v2.1/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Build records write `~` for the home folder from the start, so a record's local copy matches its committed copy and untouched records stop showing as modified (sk-4v2.1).


## Read first
- `docket show sk-4v2.1` and `docket show sk-4v2` (checklist under Details).
- Where publish shortens home to `~`: `rg -n "expanduser|Path.home|'~'|HOME" skills/dispatch/scripts/closeout.py skills/dispatch/scripts/launch.py skills/dispatch/scripts/loop_record.py skills/dispatch/scripts/*.py | head -80`. The records PR / documents step in `closeout.py` is the one that rewrites committed copies.
- Writers of `builds/<ticket>/`: `brief.md` and `loop.md` (worktree, report path, stage-log evidence), `gates.json` (cwd, logs), `report.md` paths. Readers that compare these paths with real folders: `resume`, `restart`, `round`, `retire`, `worktree_sweep.py`, `go-state.py`, `regate`.
- Measure first: in `~/dev/utils/docket`, `git diff --stat builds | tail -1` and one sample `git diff builds/<one>/loop.md`, to confirm the diff is only `~` against the full home path. Read-only.


## Tickets
sk-4v2.1

## Skills
- `tdd`:
  - **Writers:** a test fails if any writer records the full home folder (use a fake `HOME` in the test root).
  - **Readers:** each reader of a recorded path accepts both `~/…` and the full path, including records already on disk.
- **Cleanup:** a one-time script, or a `closeout.py` subcommand if that fits better (say which). It rewrites a local record only when the home folder is its sole difference from the committed copy, and lists every other changed file untouched. Dry run by default; `--apply` writes. Test both cases.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Records store `~`. Commands and settings that must run with a real path expand it when used, never when stored.
- Don't run the cleanup with `--apply` on real checkouts. Report its dry-run counts for skills and docket (read-only).


## Scope and boundaries
- **Allowed:** the dispatch scripts that write or read build-record paths, the new cleanup, tests, and `closeout.md`/`recovery.md` lines naming the cleanup.
- **Off limits:** existing git history, ticket files, docket's repo (read-only measurement only).
- **Sibling work:**
  - sk-0kq.12 edits `launch.py` `launch_worker` and the fallback (keep your `launch.py` edits away from it and expect a merge).
  - sk-xr6.106 edits `factory.yaml` rows.
  - sk-gmv.4 edits `worktree_sweep.py` (expect a merge).
  - sk-4v2.3 moves pictures out of build records.
  - Open PRs: 376, 377 (`closeout.py` captures), 371.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Writer and reader tests are red first, then green. The cleanup's dry-run counts for skills and docket are in the report.
- Gates, run with `closeout.py gate sk-4v2.1 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-4v2.1 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-4v2.1-tilde-records. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
