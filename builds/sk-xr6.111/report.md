# sk-xr6.111 report: test_coordinator_start deadline under load

Branch `fix/sk-xr6.111-cs-timeout`, worktree `~/dev/utils/skills-worktrees/sk-xr6.111-cs-timeout`, base `06b88431`. Passing HEAD: `65fb7af9`.

## Commits

- `c980bcec` fix(dispatch): let tests bound the issue deadline via env. Test-only hook in `coordinator-start`.
- `65fb7af9` test(dispatch): bound coordinator-start hang checks by a test deadline. Change to `test_coordinator_start.py`.

## Reproduction (before the fix)

Ticket asked for a reproduction under load. I did not reproduce a failure. What I measured:

- The hang check `test_issue_deadline_after_run_reports_address` runs `coordinator-start` with its own 9s alarm under a 10s harness `subprocess.run` timeout. On the original code it took 9.04s, 9.05s, 9.08s, 9.04s, 9.06s at loads 12.4, 12.5, 18.0, with a parallel `nice -n 19 run_tests.py` running. All passed.
- So the margin is about 1s. A load spike that eats that margin would trip the 10s timeout. I did not observe that happen.

## Fix

- `coordinator-start` reads `COORDINATOR_START_ISSUE_DEADLINE` for the headless `--issue` alarm. Default is still 9, so production behaviour is unchanged. This is the test-only hook the brief allowed.
- The two hang tests set `HANG_DEADLINE = 5` via that variable, so a hang ends at the script's 5s deadline.
- The harness `subprocess.run` backstop for `--issue` goes from 10s to 60s. It only fires if the script ignores its own deadline, so it is not racing load. The `communicate` timeout in the concurrent path also goes to 60s.
- Why 5s: the normal `--issue` path (`test_issue_docket_wire_contract`) took 0.14s under load, so 5s gives about 35x headroom for the pre-`hc run` path. The stub's `BLOCK_GET` alarm is 12s, which is still above 5s.
- Other tests are unchanged.

## Evidence

Loaded passes (`python3 -m unittest discover -s skills/dispatch/scripts -p test_coordinator_start.py`, with `nice -n 19 run_tests.py -s skills/dispatch/scripts` running beside it):

| Pass | Result | Time | Load |
|---|---|---|---|
| 1 | OK, 83 tests | 41.8s | 17.0 |
| 2 | OK, 83 tests | 42.7s | 20.5 |
| 3 | OK, 83 tests | 40.3s | not sampled (background run beside the full suite) |

Hang tests after the fix, under load ~13–15: subprocess 5.04s for each hang test. Normal wire-contract path 0.14s.

Mutation check: a copy of `skills/dispatch` with the alarm line replaced by `pass` (deadline removed) was kept outside the worktree at `/var/tmp/sk-xr6.111-cs-timeout/` and then deleted. Both hang tests failed against it:
- `test_issue_deadline_includes_lock`: ERROR, `TimeoutExpired` at the 60s backstop.
- `test_issue_deadline_after_run_reports_address`: FAIL.

So a real hang still fails.

## Review (code-review, in-session)

- Standards: no findings. The diff is small, matches the existing style, and adds no new dependency.
- Spec: meets sk-xr6.111. The hang checks use a test-controlled deadline and still fail on a real hang. The production default is unchanged.
- Risk: `COORDINATOR_START_ISSUE_DEADLINE` is now read by production code. If it is set in a real environment, the headless `--issue` deadline changes. A bad value makes `int()` raise before the command runs, so it fails closed. Nothing sets it outside the tests. Consider a dedicated name, or stripping it from the environment in production, if that is a concern.

No Critical or Important findings, so no fixes were needed.

## Gates

Run at HEAD `65fb7af9`:

1. `python3 scripts/check.py`: exit 0. 63 skills, 0 errors.
2. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`: OK, 1294 tests across 28 modules, 4 jobs, 787.0s.
3. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`: OK, 1294 tests across 28 modules, 4 jobs, 721.1s.

Not done: `closeout.py gate sk-xr6.111 --gate-timeout 5400` refused to run. Its message is `refused at check_gate sk-xr6.111: run at the root of the main checkout`. The main checkout (`~/dev/utils/skills`) is on `main` with other sessions' uncommitted edits, so I did not run the gate there, since it would test `main`, not this HEAD. The gate record for `65fb7af9` therefore does not exist. The coordinator needs to decide how to record it. The `--gate` form run from `~/dev/utils/skills` has the same problem.

## Remaining work

- Record the closeout gate for `65fb7af9` (see above).
- Publish: the coordinator pushes the branch and opens the PR. Build sessions do not push.
- Discovered work, not filed: the env-var name in production code (see Risk).
