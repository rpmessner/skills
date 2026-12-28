# Brief: sk-6r4.3

## This build
- Ticket: sk-6r4.3
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-6r4.3-cancel-gate on fix/sk-6r4.3-cancel-gate
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-6r4.3-cancel-gate
- Base: b2d82622692c00a87d766c42206ebcda2bd0a509
- Report: ~/dev/utils/skills/builds/sk-6r4.3/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
Stopping a build's check-run terminal really cancels the run. The whole `closeout.py gate` process tree ends, queued or running, and its place in the gate queue and its lane are given up at once. The coordinator's own detached publish and regate runs keep surviving on purpose (sk-6r4.3, epic sk-6r4).


## Read first
- `docket show sk-6r4.3`: the Details checklist and the 2026-12-27 docket-8xg.1 observation. There, `hc kill t1023` left `timeout 7500` → `closeout.py gate` → `_supervise_gate_admission` → `gate_slot.py` alive about 30 minutes later, still second in the queue.
- `skills/dispatch/scripts/closeout.py`: `_supervise_gate_admission`, `run_gates`, and the `start_new_session=True` spawns (around lines 163, 264 and 3155). Find where `gate_slot.py` lives; it's not under `skills/dispatch/scripts/`.
- How builders start the gate: `factory/workers/builder/worker.md` Build loop (`hc run --bg`). How the coordinator runs publish and regate: detached, often `run_in_background` from Claude Code or `nohup`. Read `closeout.md`.


## Tickets
sk-6r4.3

## Skills
- `diagnosing-bugs`: reproduce first, with real processes. Start a gate that has to queue (hold the slot with another run) in a throwaway Herdr terminal, then `hc kill` it. List what survives (`ps -o pid,pgid,sid,ppid,cmd`). Then do the same mid-run. Record both before changing code.
- `tdd` for the fix at the process boundary: a real child tree, a real hang-up or terminal loss, and an assertion that nothing survives and the queue place is freed. Keep the tests fast and hermetic.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Tie the run's lifetime to its controlling terminal or parent, whichever your reproduction shows. For example, watch for a hang-up or parent death and kill the process group, using your own session's group. Don't kill by name or pattern; the hooks refuse `pkill -f` and `killall`.
- The coordinator's detached runs must keep working. If they rely on surviving a hang-up, make that explicit (for example a flag or an environment variable the coordinator's publish path sets), and document it in `closeout.md`.
- The owner's Go covers editing `closeout.py` (protected under the pause plan). The owner approves the PR.


## Scope and boundaries
- **Allowed:** `closeout.py` gate run and supervision, the gate slot helper, `closeout.md`, tests.
- **Off limits:** the gate commands, docket, the merge queue's logic (sk-6r4.1, merged), `factory.yaml` and the worker files (unless the builder's wait line needs one word; ask first).
- **Sibling builds:** sk-xr6.121 (`go-state.py` and `launch.py` slots) and sk-0kq.16 (`launch.py` models and `factory.yaml`) are running. No overlap expected.
- **Real processes:** probes start and stop only processes this build started, by pid or process group. Never touch the coordinator's runs or other builds' gates. Several are live on this machine.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Every checklist item in the ticket's Details holds, with the reproduction (before and after) in the report.
- Gates, run with `closeout.py gate sk-6r4.3 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.3 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.3 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-6r4.3-cancel-gate. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
