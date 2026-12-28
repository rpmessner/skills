# Brief: sk-xr6.123

## This build
- Ticket: sk-xr6.123
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.123-grant-jobs on fix/sk-xr6.123-grant-jobs
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.123-grant-jobs
- Base: 6b5573010ea6ad95f593b0728f5d4c1ac856bb65
- Report: ~/dev/utils/skills/builds/sk-xr6.123/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
A prepared design round asks for and redeems the right slot job, not 'new'. A fresh step-up round with a limited step-up model and an existing report takes the documented fallback and redeems the grant it holds. Neither grant lapses (sk-xr6.123).


## Read first
- `docket show sk-xr6.123` and `docket show sk-xr6.97`.
- `launch.py`: slot job selection (`job = 'step_up' if ... else 'fix_round'`, `resume`, design rounds and after_pick), `require_grant`, `stopped_step_up_grant`, and the round path in `start`.
- `skills/dispatch/models.md` on step-up and limits.


## Tickets
sk-xr6.123

## Skills
- `diagnosing-bugs` first: reproduce both with fakes in `test_launch.py`.
  - (a) A prepared design round: which job does it ask for, and which grant does it redeem?
  - (b) A fresh step-up (a Sol build at step_at) with Astra marked limited and a report already present: which job does it ask for, does it stay on Sol as models.md says, and does it redeem the grant docket gave?
- Then `tdd`: the design round uses its own job, and the step-up case asks for `fix_round` when it won't step up. Ordinary build and fix-round grants are unchanged.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Follow models.md: if the step-up target is limited, the round stays on Sol and is a plain fix round.


## Scope and boundaries
- **Allowed:** `launch.py` slot job choice and redemption, tests, and `models.md` only if a rule is unclear.
- **Off limits:** `closeout.py`, `loop_record.py`, `factory/`, `factory.yaml`, docket.
- **Sibling work:** sk-xr6.122 (building now) touches slot ask withdrawal. Several approved PRs that touch launch.py are merging. Keep the change local.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above is covered by a test.
- Gates, run with `closeout.py gate sk-xr6.123 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.123 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.123 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.123-grant-jobs. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
