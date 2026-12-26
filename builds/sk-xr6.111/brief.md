# Brief: sk-xr6.111

## This build
- Ticket: sk-xr6.111
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.111-cs-timeout on fix/sk-xr6.111-cs-timeout
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.111-cs-timeout
- Base: 06b884319844c0bdd245e2e3ff3b63e5b50c53f0
- Report: ~/dev/utils/skills/builds/sk-xr6.111/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
`test_coordinator_start` no longer fails on a 10-second wall-clock timeout when the machine is busy, and still fails when `coordinator-start` really hangs (sk-xr6.111).


## Read first
- `docket show sk-xr6.111`.
- `skills/dispatch/scripts/test_coordinator_start.py` → `launch()` (the `timeout=10 if '--issue' in args`) and `test_issue_deadline_after_run_reports_address`.
- How `coordinator-start --issue … --headless` waits: `rg -n "deadline|timeout" skills/dispatch/scripts/coordinator-start`.


## Tickets
sk-xr6.111

## Skills
- `tdd`:
  - reproduce first: run that test with a parallel `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts` beside it until it times out, or show it's near the limit;
  - then fix, so it passes three times in a row under the same load;
  - keep or add a check that a real hang still fails.
- Prefer a deadline the test controls (an env var or fake clock the script already reads) over a bigger number. If you raise the number, say why it's still a meaningful bound.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Don't change what `coordinator-start` does.


## Scope and boundaries
- **Allowed:** `test_coordinator_start.py`, plus a test-only hook in `coordinator-start` if the deadline needs one (say so).
- **Off limits:** other tests.
- **Sibling work:** sk-xr6.110 changes `run_tests.py` and splits large test files (likely not this one).


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The reproduction, then three passes under load, are in the report.
- Gates, run with `closeout.py gate sk-xr6.111 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  3. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.111 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.111-cs-timeout. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
