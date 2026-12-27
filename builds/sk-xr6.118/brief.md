# Brief: sk-xr6.118

## This build
- Ticket: sk-xr6.118
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.118-load-flakes on fix/sk-xr6.118-load-flakes
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.118-load-flakes
- Base: a29da7a011ac0082809b2ef0eaa8427eb31f4bec
- Report: ~/dev/utils/skills/builds/sk-xr6.118/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
Make the dispatch tests that race a child process or rely on short subprocess timeouts pass under heavy load, so a busy machine no longer fails a gate that passes on a quiet one (sk-xr6.118).


## Read first
- `docket show sk-xr6.118`: the named tests and the failure evidence.
- Failure logs:
  - `builds/sk-xr6.108/gate-fail-1.log` (`test_gate_timeout_kills_process_group`: `child.pid` not yet written);
  - `builds/sk-04s.11/gate-fail-2.log` and `builds/sk-04s.12/gate-fail-2.log` (10 to 20 second subprocess timeouts in test_closeout).
- `skills/dispatch/scripts/test_closeout.py`, `test_launch.py`, and how `run_tests.py` runs parts in parallel.


## Tickets
sk-xr6.118

## Skills
- `diagnosing-bugs`: reproduce each flake under artificial load first (for example `stress-ng --cpu 0` if installed, or a busy loop per core started and stopped by you, by PID), then fix and show it passing under the same load.
- `tdd` only where a helper is added (for example a wait-for-file-with-deadline helper used by the tests).


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Tests only; no product timeout in closeout.py or launch.py changes.
- Replace fixed sleeps and races with waits on a file or event with a generous deadline. Raise test subprocess timeouts to a generous value, or scale them by one env factor that run_tests.py sets. Don't skip or delete tests.
- Stop every load process you start, by its PID, before reporting.


## Scope and boundaries
- **Allowed:** test files under `skills/dispatch/scripts/` and `scripts/`, plus `run_tests.py` if a factor is passed through.
- **Off limits:** product code, docket, foreman.
- **Sibling work running now:** sk-04s.14 (t89q) and sk-xr6.117 (t89y) add tests to test_launch.py and test_closeout.py, and several reviewed branches edit test_closeout.py. Keep each edit local to the flaky tests.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each named test, and any other timing flake you find, passes repeatedly under load. Report the before and after runs.
- Gates, run with `closeout.py gate sk-xr6.118 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.118 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.118 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.118-load-flakes. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
