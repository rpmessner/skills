# Brief: sk-04s.16

## This build
- Ticket: sk-04s.16
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.16-step-attempts on feat/sk-04s.16-step-attempts
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.16-step-attempts
- Base: 03cb231e47213be7c738b73fec8695fcb15d24d2
- Report: ~/dev/utils/skills/builds/sk-04s.16/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
`builds/<t>/steps-<point>.json` keeps every attempt at a project's custom steps, with timing per step, in the shape agreed with docket-n0r.8, and current readers keep working (sk-04s.16).


## Read first
- `docket show sk-04s.16`: its three notes are the settled shape.
  - `{point, steps}` stays, with step fields unchanged.
  - New optional top-level `earlier_attempts`: an array of step arrays, oldest first.
  - `steps` is always the latest attempt.
  - A new attempt starts when `run_custom_steps` starts a new run, not on each per-step write.
  - Each step entry, in `steps` and in every earlier attempt, also gets:
    - `ended` (UTC ISO 8601);
    - `seconds` (a number);
    - `timed_out` (a bool, true exactly when status is `timeout after …`);
    - `limit_seconds`, copied from the step.

    `time` stays the start time.
- `skills/dispatch/scripts/closeout.py` `run_custom_steps` and its readers (`grep -n "steps-" skills/dispatch/scripts/*.py`). Main now has sk-04s.13 (saved and current custom steps) and sk-04s.12 (install from settings).
- `skills/dispatch/scripts/launch.py`: the docstring saying close-out never reads docket settings is stale (close-out now reads current custom steps). Fix that sentence.


## Tickets
sk-04s.16

## Skills
- `tdd` at the `closeout.py` CLI with the existing fakes:
  - a step fails, then passes on retry: the file holds both attempts in order, and `steps` is the passing one;
  - a first-time pass looks like today's file plus the new per-step fields and no `earlier_attempts`;
  - a timeout sets `timed_out: true` and `limit_seconds`;
  - `seconds` is ended minus started;
  - existing readers of `steps` still pass.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- The shape above is agreed with docket-n0r.8's builder. Don't change field names or meanings. Everything is additive.
- `closeout.py` is protected under the pause plan, but this unblocks project settings (owner-approved exception). The owner approves the PR.


## Scope and boundaries
- **Allowed:** `closeout.py` `run_custom_steps` and its result writing, the launch.py docstring sentence, `closeout.md` if it describes the file, tests.
- **Off limits:** which steps run and when (sk-04s.5 and .13), gate-fail logs, docket, factory.yaml.
- **Sibling builds:** sk-6r4.3 (running) edits `closeout.py` gate supervision. sk-xr6.121 and sk-0kq.16 edit `launch.py` (slots and models). Keep to the step-result code and that one docstring sentence.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above has a test.
- Gates, run with `closeout.py gate sk-04s.16 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.16 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.16 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.16-step-attempts. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
