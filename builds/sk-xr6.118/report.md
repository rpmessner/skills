# sk-xr6.118 — Dispatch timing flakes

## Changes

- `skills/dispatch/scripts/test_closeout.py`: the process-group fixtures publish the child PID before signaling acquisition, so the execution budget starts after the child is ready. The assertions still require a timeout, captured output, and child cleanup. The stubborn child cannot exit naturally within the harness deadline. The publish fixture releases the checkout lock only after publish reports waiting, or keeps holding it through the timeout case.
- `skills/dispatch/scripts/test_closeout.py`, `test_launch.py`, and `test_instruct.py`: selected test-runner deadlines are now 120 seconds instead of 5–20 seconds. Tests that exercise admission, execution, and lock timeouts still assert the expected behavior. No product code, product timeout default, runner, or test count changed.

## Load evidence

Repro scripts and logs: `~/dev/utils/skills/builds/sk-xr6.118/evidence/`. The same load for before/after runs was four nice-9 busy loops pinned to CPU 15, with test subprocesses pinned to that CPU at nice 19. All 28 recorded burner PIDs were terminated and reaped; the temporary baseline checkout was deleted.

- `before.log` / `after.log`: the baseline failed 5/11 tests: both process-group tests exceeded their whole-CLI elapsed limits, queue progress missed its deadline, admission wait was cut short by the launch deadline, and the post-acquisition capture test hit a 10-second harness timeout. The revised suite passed 33/33 across three rounds. That capture test still checks all 12,000 lines on each stream. The separate historical `~/dev/utils/skills/builds/sk-xr6.108/gate-fail-2.log` also records its zero-stdout failure at load average 53.
- `boundaries-before.log` / `boundaries-after.log`: with a 2-second delay at gate-shell startup and a 12-second delay before the launch CLI, the baseline reproduced the missing `child.pid` and two `prepare` harness timeouts (one per test module). The probe bypasses only the baseline elapsed assertion so the underlying missing PID is visible. The revised tests passed 6/6 over two rounds with the same delays and contention.
- `final-focused.log`: 10/10 over two rounds for stubborn-group SIGKILL, closed admission pipe, admission timeout, push-lock timeout, and regate timeout.
- The first recorded gate passed commands 1–6, then found the same 10-second harness limit in `test_instruct.Instructions.test_ordinary_done_replay_does_not_release_stop_hold` on Python 3.9 (`~/dev/utils/skills/builds/sk-xr6.118/gate-fail-1.log`). The Python 3.9 boundary probe reproduced the timeout before the change and passed 3/3 afterward (`instruct-before.log` / `instruct-after.log`).

## Review notes

- **Standards — Ready.** Test changes stay local to the failing fixtures and use Python 3.9-compatible APIs. Fixed a review finding that a stubborn child with a 60-second sleep could exit naturally before the 120-second harness failed.
- **Spec — Ready.** No tests skipped or deleted. Launch/setup deadlines are separated from behavioral assertions; lock release and group readiness are tied to events. No product or visual changes.
- **Risk — Ready.** The concurrency changes stay within test-owned fixtures. The focused CLI tests exercised both lock outcomes and verified that normal and stubborn child processes disappeared after cancellation. The artificial contention was CPU-only; no claim is made about unrelated I/O faults.

## Final gate

Passing HEAD: `0b7a934e0e54b56006a8445fd5e5d060b9988963`. Commits: `e559ddcb2c5d7e7e0f842902a5d5fb644f92d54e` (closeout/launch) and `0b7a934e0e54b56006a8445fd5e5d060b9988963` (instruct). No remaining build work.

From `~/dev/utils/skills`, in Herdr terminal `t8d0`:

```sh
nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.118 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Exit 0: `check_gate sk-xr6.118: ok`; `gates fix/sk-xr6.118-load-flakes: ok`. All eight exits are zero in `~/dev/utils/skills/builds/sk-xr6.118/gates.json`. Worktree is clean. `docket check`: valid, zero errors, existing warnings.

Finished Herdr terminals for coordinator retirement: `t8bp`, `t8bz`, `t8c9`, `t8cj`, `t8cq`, `t8cy`, `t8cz`, `t8d0`. No agent test sessions started.
