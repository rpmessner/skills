# Brief: sk-xr6.95

## This build
- Ticket: sk-xr6.95
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.95-early-regate on feat/sk-xr6.95-early-regate
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.95-early-regate
- Base: 4b67e32cb50d101476d0ee8a0355a6c993f5305a
- Report: ~/dev/utils/skills/builds/sk-xr6.95/report-r3.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
When main moves, the coordinator regates the next pull request in line while it waits for the owner's Approve, so it can merge as soon as it's approved. On 2026-12-23 PR 350 opened seconds before 348 merged; its gates reran only after the Approve, about 26 minutes with 9 of 10 slots idle. The owner answered sk-q-a6bb07b22daf3c17: "File it, next in line only".


## This round
PR 359 was sent back: it conflicts with main at 0a9cf0d (main now has sk-xr6.101, which gives `closeout.py regate` its own `--gate-timeout`, plus sk-xr6.99, sk-gmv.1, sk-xr6.100, sk-xr6.102 and sk-dvd). Merge main and resolve the conflicts first. Keep both sides: sk-xr6.101's regate timeout and your early regate.

Then the second problem: `closeout.py regate sk-xr6.95` has failed twice on the same gate.

**Evidence:**
- `builds/sk-xr6.95/gate-fail-3.log` and `gate-fail-4.log`: `python3 .claude/skills/verify-merge-approval/check.py` "timed out after 1800 seconds" with empty stdout and stderr. The second time nothing else was running.
- Run directly, the same check passes:
  - on main `1276e00`: 70 s;
  - on this branch's head `0a9cf0d`: 165 s;
  - on a detached trial merge of the head with current main, under `sh -ec … </dev/null`: 156 s.
- The publish gates passed twice under `--gate-timeout 5400`, but I don't know how long this check took there.
- sk-xr6.98's regate (PR 362), on main without this branch, passed all eight gates, this one included.

So something in regate's context, together with this branch's `world.py` and `check.py` changes (the fetched main, `gates_seen`, `move_main`), stops the check from finishing. Suspects to rule in or out, in order:
1. Ruled out: the main checkout git lock. The check finished normally while I held `ask.git_lock()`. Still open: the gate supervisor. `run_gate` passes the publish lock and admission fds into the check's process (`pass_fds`, `_supervise_gate_admission`), and the check imports `closeout.py`. A patched path may now reach a blocking `flock` or the admission pipe that the outer gate already holds.
1b. Or it's merely slow under the supervisor: the check prints only at the end, so a silent 30 minutes can be a slow run. The publish runs passed under 90 minutes. Time it under `run_gate` to tell the two apart.
2. A real `git fetch` or `docket` call that the model doesn't patch, inheriting regate's environment (GIT_* variables, cwd in the trial tree, the gate-slot env).
3. Anything else that differs between the gate runner and a direct run.

**Do:**
- Reproduce under the real conditions: hold the lock regate holds (or run `closeout.py regate` against a scratch repo, as the existing tests do), then run the check. Confirm the hang.
- Fix the cause. If it's a lock, the model must not take a real lock. Add a test that fails while the hang exists, for example the check finishing under a held lock with a short timeout.
- Rerun the eight gates through `closeout.py gate sk-xr6.95 --gate-timeout 5400`, and record in the report how long `verify-merge-approval/check.py` takes.
- Note: main now has sk-xr6.99, sk-gmv.1, sk-xr6.100 and sk-dvd. Merge main first.

## Read first
- `docket show sk-xr6.95` in the main checkout.
- `AGENTS.md` in the worktree.
- `skills/dispatch/closeout.md`: publish, approved, regate, merge, and the "Base moved while the PR is open" section.
- `skills/dispatch/scripts/closeout.py`: `regate`, `approved`, `require_gates`, `gate_record`, `passing`, the receipt in `gates.json` (`base`, `tip`, `tested`) and how `approved` checks the base and head.
- `.claude/skills/verify-merge-approval/SKILL.md` and its `check.py`. Run it if you touch `approved` or the gate record.


## Tickets
sk-xr6.95

## Skills
- First check whether `closeout.py regate <ticket>` already runs before an Approve, and whether `approved` then reuses its receipt with no new run when main hasn't moved. Write that as a test at the `closeout.py` CLI seam (`test_closeout.py`).
- If both hold, the change is docs only, plus that test. If not, use `tdd` for the smallest `closeout.py` change that makes them hold.
- Use `verify-merge-approval` if `approved`, `require_gates`, `gate_record` or `passing` change.


## Decisions already made
- Only the next pull request in line, by the coordinator's merge order. Never the ones further back.
- Once per base: don't regate again for the same main SHA.
- Approval rules don't change: the exact-head approval, and the merge-time check that the base still matches. A receipt for an older base is never accepted.
- If the early regate fails, the coordinator says so before the owner approves: the procedure names where (the PR's ticket via `loop_record.py`, and the coordinator's report to Ryan).


## Scope and boundaries
- **Allowed:** `skills/dispatch/closeout.md`, `skills/dispatch/go-queue.md` if it names the order; `closeout.py` and `test_closeout.py` only if the check above shows it's needed.
- **Off limits:** `launch.py`, the merge guard in the dotfiles hooks, docket, foreman.
- **Sibling work:** sk-xr6.93 and sk-xr6.94 are building in `launch.py` and `model_fallback.py`; sk-xki in `loop_record.py` and the dispatch docs (it changes the `--event` examples): keep doc edits in `closeout.md` local to this rule.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp`, one full suite at a time, focused tests with `nice -n 19`.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- Tests show: a regate before Approve with main unchanged lets `approved` pass without another gate run; a later move of main makes the old receipt unusable.
- `closeout.md` says when to regate the next PR, that it happens once per base, and what to do if it fails.
- These gates pass:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd "~/dev/utils/skills" && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.95 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.95-early-regate. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
