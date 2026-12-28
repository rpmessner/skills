# Brief: sk-6r4.4

## This build
- Ticket: sk-6r4.4
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-6r4.4-queue-skip-unready on fix/sk-6r4.4-queue-skip-unready
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-6r4.4-queue-skip-unready
- Base: 03cb231e47213be7c738b73fec8695fcb15d24d2
- Report: ~/dev/utils/skills/builds/sk-6r4.4/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
One approved pull request that isn't ready (mid-republish, gates for another head, or origin ref behind the PR) no longer stops `closeout.py queue`. It's skipped with a printed note, and the rest are listed, checked and merged as before (sk-6r4.4, epic sk-6r4).


## Read first
- `docket show sk-6r4.4`.
- `skills/dispatch/scripts/closeout.py`: `candidates`, `queue`, `queue_gate`, `require_gates` and `gate_record`. `skills/dispatch/scripts/merge_queue.py` (`QUEUE`, `HANDOFF`). `skills/dispatch/closeout.md`, the repo-coordinator queue bullet.
- How publish removes `gates.json` before rerunning gates (`gates()`), and the publish lock, if one exists per ticket.


## Tickets
sk-6r4.4

## Skills
- `tdd` at the `closeout.py queue` and `queue --gate` CLI with the existing fake forge and bare origin:
  - three approved PRs, one with `gates.json` removed: a skip line for it, the other two checked together, the first merge offered;
  - gates recorded for an older head: skipped;
  - origin ref behind the PR head: skipped;
  - all three ready: behavior unchanged;
  - plain `queue` (list) also skips with the note instead of refusing.
- `verify-merge-approval` and its model if `merge_queue` states change.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Not ready means skip and note, never merge. An unapproved or stale-approval PR stays excluded as today.
- `queue --next` still refuses on any change to an entry it already checked. Don't loosen the handoff.
- If you add a state, add it to `merge_queue.QUEUE` with its effect, so the table stays the source of truth.


## Scope and boundaries
- **Allowed:** `closeout.py` `candidates` and queue printing, `merge_queue.py`, `closeout.md`, tests, and the verify-merge-approval model if states change.
- **Off limits:** approval rules, the batch check, bisection, the handoff checks, docket, factory.yaml.
- **Sibling work:** 13 approved or reviewed branches are waiting to publish or merge, and several touch `closeout.py` (sk-6r4.3 gate supervision, sk-04s.16 custom steps, sk-04s.19 design check, sk-xr6.122 slot withdrawal). Keep to the queue code.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above has a test.
- Gates, run with `closeout.py gate sk-6r4.4 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.4 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.4 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-6r4.4-queue-skip-unready. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
