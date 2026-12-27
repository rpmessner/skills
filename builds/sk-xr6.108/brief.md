# Brief: sk-xr6.108

## This build
- Ticket: sk-xr6.108
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.108-gh-burst-retry on fix/sk-xr6.108-gh-burst-retry
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.108-gh-burst-retry
- Base: aa7472c5c8f5d1422103b6ae5f493cd874409d93
- Report: ~/dev/utils/skills/builds/sk-xr6.108/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Close-out steps that hit GitHub's short-burst GraphQL limit wait and retry on their own, for a bounded time, instead of stopping halfway (sk-xr6.108).


## Read first
- `docket show sk-xr6.108`.
- `skills/dispatch/scripts/closeout.py`:
  - `rg -n "rate limit|GraphQL|def gh|subprocess.run\(\['gh'" skills/dispatch/scripts/closeout.py` finds where `gh` is called and where "GitHub GraphQL API rate limit exceeded; wait a few minutes" is raised;
  - the `approved`, `publish` `pull_request` step and `regate` paths.
- Existing fake-`gh` tests in `test_closeout.py`.


## Tickets
sk-xr6.108

## Skills
- `tdd` at the shared `gh` call helper. Red first:
  - a fake `gh` that fails twice with the burst message, then succeeds, lets `approved` and `publish`'s `pull_request` finish in one run;
  - a fake that keeps failing makes them refuse after the bound with today's rerun message.
- Make sleeping injectable, so tests don't wait.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Retry only the burst ("secondary") limit message. Hourly quota exhaustion (remaining 0 with a reset time) still refuses, with the reset time.
- Back off 30 s, 60 s, 120 s, 240 s, capped at about 10 minutes in all. Honour `Retry-After` or `x-ratelimit-reset` when present.
- Never retry the merge itself: the coordinator runs the pinned merge alone.


## Scope and boundaries
- **Allowed:** `closeout.py`'s `gh` helper and its callers' error handling, `test_closeout.py`, and a `closeout.md` line.
- **Off limits:** the pinned merge command; docket.
- **Sibling work:**
  - sk-4v2.1 (record paths in `closeout.py`, `launch.py`, `loop_record.py`) and sk-4v2.3 (`closeout.py` picture and records steps): expect merges in `closeout.py`.
  - PR 377 (sk-gmv.5) deletes capture checks in `closeout.py`.
  - sk-0kq.12 edits `launch.py`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The red/green tests above pass.
- Gates, run with `closeout.py gate sk-xr6.108 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.108 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.108-gh-burst-retry. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
