# Brief: sk-xr6.110

## This build
- Ticket: sk-xr6.110
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.110-split-tests on perf/sk-xr6.110-split-tests
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.110-split-tests
- Base: 06b884319844c0bdd245e2e3ff3b63e5b50c53f0
- Report: ~/dev/utils/skills/builds/sk-xr6.110/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
`run_tests.py` splits the slowest test modules into parts that run as separate processes. A full skills test pass then takes about half the time, with the same tests on both Python versions (sk-xr6.110).


## Read first
- `docket show sk-xr6.110`. Details has the 2026-12-25 measurements: 228 s split against about 10 minutes unsplit, and the every-Nth split.
- `skills/dispatch/scripts/run_tests.py` (one process per `test*.py`, a quarter of the cores, per-module timeout) and its tests; the runner's line in `AGENTS.md`/`CLAUDE.md` ("House scripts require Python 3.9+…").
- Prior work: sk-f6d (`docket show sk-f6d`).


## Tickets
sk-xr6.110

## Skills
- `tdd` at the runner:
  - a module over a size threshold is run as N parts;
  - each part is its own process with the per-module timeout;
  - the parts' test counts add up to the unsplit count;
  - a failing test in any part fails the run and names the module, part and test.
- Choose split modules by test count (a threshold), not a hard-coded list, so new large modules split too. Say which threshold you chose and why.
- Review the default job count. Keep it tied to the cores, and say what you chose.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Same tests, same two Pythons, still one full pass at a time across the machine. Running `mutants.py` or `verify-merge-approval/check.py` beside the suites is a later step, not this ticket.
- Every-Nth splitting is enough. Tests that turn out to depend on order or shared state are a finding: fix the test's isolation where it's small, otherwise report it.


## Scope and boundaries
- **Allowed:** `run_tests.py`, its tests, the runner's line in `CLAUDE.md`, and test-isolation fixes in `test_*.py` that splitting exposes.
- **Off limits:** what any test checks; the gate list.
- **Sibling work:**
  - PR 386 (sk-xr6.108) adds tests in `test_closeout.py`.
  - sk-04s.2 adds tests in `test_launch.py`.
  - PR 383 (sk-4v2.1) adds `test_tilde_records.py`.
  - Merges in those test files are likely.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The red/green tests above pass.
- The report has: the count before and after on both Pythons (they must match), three full passes in a row passing while another repo's tests run (note the load average), and the full-pass time before and after.
- Gates, run with `closeout.py gate sk-xr6.110 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.110 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.110-split-tests. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
