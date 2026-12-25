# Brief: sk-xr6.98

## This build
- Ticket: sk-xr6.98
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.98-resume-grant on fix/sk-xr6.98-resume-grant
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.98-resume-grant
- Base: ff0b51707883c408ac4204fee6842ea3036394e7
- Report: ~/dev/utils/skills/builds/sk-xr6.98/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
A fix round redeems a live `resume` grant for the same ticket, as sk-xr6.97 made it redeem a `step_up` grant (sk-xr6.98). docket-nwi.52 and docket-nwi.53 are blocked: `round --model` refuses "slot granted to resume, not fix_round", and docket won't queue a `fix_round` ask while the `resume` grant is live.


## Read first
- `docket show sk-xr6.98` and `docket show sk-xr6.97`, in the main checkout.
- `AGENTS.md` in the worktree.
- `skills/dispatch/scripts/launch.py`: `inherited_step_up` and its call site in `start()` (grant selection for resuming rounds), and `require_grant`.
- `test_launch.py`: `test_stale_step_up_grant_covers_a_fix_round_that_does_not_step_up` and `test_round_cannot_use_another_jo…`, as models.


## Tickets
sk-xr6.98

## Skills
- Use `tdd` at the `launch.py` CLI seam. The first red test: a fix round with a live `resume` grant redeems it, sends the round, and prints the line naming the `resume` grant.


## Decisions already made
- Widen only `fix_round` with a live `step_up` or `resume` grant. All other pairs still refuse, and the existing other-pair test must still pass.
- Rename the helper (for example `inherited_finishing_grant`), and print the grant's actual job in the message.


## Scope and boundaries
- **Allowed:** `launch.py` (that helper and its call site) and `test_launch.py`. Add a sentence to `models.md` if it names the `step_up` case.
- **Off limits:** docket, selection rules, and other jobs.
- **Sibling work:** sk-78y (`launch.py` `claude_command`) and sk-zss.7 (`closeout.py`) are building, and PR 359 (`closeout.py`) is in a fix round. Keep the change local.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp` and `--gate-timeout 5400`, one full suite at a time; focused tests with `nice -n 19`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Tests:
  - `resume` grant → fix round redeems it;
  - `step_up` still works;
  - another pair still refuses.
- These gates pass:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.98 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.98-resume-grant. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
