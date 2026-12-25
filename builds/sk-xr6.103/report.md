# Report: sk-xr6.103 — dispatch tests isolate XDG_STATE_HOME

Build: sk-xr6.103-xdg-state on `fix/sk-xr6.103-xdg-state` (worktree `~/dev/utils/skills-worktrees/sk-xr6.103-xdg-state`). Base `afbb56ef`. Commit `7ebf0a8d`.

## What changed

Test-only. Three env setups now isolate the XDG state and cache dirs under each test root, matching `test_launch.py`, `test_go_state.py` and `test_harness_question.py`:

- `skills/dispatch/scripts/test_closeout.py` (`CloseoutTest.setUp`): `XDG_STATE_HOME=<root>/state`, `XDG_CACHE_HOME=<root>/cache`.
- `skills/dispatch/scripts/test_instruct.py` (`Instructions.setUp`): same two variables under the tmp root.
- `skills/dispatch/scripts/test_ask.py` (`AskTest.setUp`): same two variables under the tmp root.

Nothing outside `skills/dispatch/scripts/test_*.py` changed. `model_fallback.py` and the real state path are untouched.

## Evidence

Red, before the fix, with `XDG_STATE_HOME=$HOME/.local/state` exported:

    test_closeout.FactoryStageTest.test_retire_closes_prepared_only_build
    AssertionError: 2 != 0 : launch: Command '['pi', '--list-models']' returned non-zero exit status 1.

Green after the fix, same command: `Ran 1 test ... OK`.

Full suites after the fix (`run_tests.py`, one run at a time, `nice -n 19`):

| Suite | XDG_STATE_HOME exported | Unset |
|---|---|---|
| `skills/dispatch/scripts` | 1294 tests, 28 modules, OK | 1294 tests, 28 modules, OK |
| `scripts` | 64 tests, 5 modules, OK | 64 tests, 5 modules, OK |

Logs are in the scratchpad (`dispatch-exported-2.log`, `dispatch-unset.log`, `scripts-exported.log`, `scripts-unset.log`).

Not measured: I did not run the full suite with the variable exported before the fix, so I have no pre-fix failure count to compare against the ticket's "86 test_closeout tests". The exported run now passes in every module, so no other module leaks; I did not find a module to fix beyond the three above.

## Review findings

- **Standards:** pass. The edits copy the existing env-setup pattern. No findings.
- **Spec (sk-xr6.103):** pass. Red reproduced, green after; both suites pass with the variable exported and unset.
- **Risk:** not applicable beyond test env. No persistence, wire format, public API, shared config or concurrency is touched. No findings.

Fixed: none needed. Open: none.

## Remaining work

None for this ticket.

## Discovered work

None.

## Process notes

- Briefly ran two copies of the dispatch suite in this worktree (a background subshell I thought had died, then a relaunch). I stopped both by PID and discarded their output; every number above comes from single runs.
- My first exported run sent its output to a file I later deleted, so its result was lost; I reran it. A stray `/tmp/dummy` from that step was removed.

## Gates

Run from the main checkout with `XDG_STATE_HOME` exported, against tip `7ebf0a8db86a988e7f6bf857fa753ea54fa95b83`. Recorded in `~/dev/utils/skills/builds/sk-xr6.103/gates.json` with `check gate pass` in `loop.md`.

Command:

    cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.103 --gate-timeout 5400 --gate 'python3 scripts/check.py' --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' --gate 'python3 .claude/skills/verify-merge-approval/check.py' --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'

Results, all exit 0:

1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Final terminal output: `check_gate sk-xr6.103: ok`, `gates fix/sk-xr6.103-xdg-state: ok`, `GATE_EXIT=0`. The gate ran in its own terminal `t81c` (label `ticket=sk-xr6.103`, `scratch=1`), which has exited; it is left for the coordinator to remove. No other terminals were started.

## Commits

- `7ebf0a8d` test(sk-xr6.103): isolate XDG_STATE_HOME and XDG_CACHE_HOME in dispatch tests
