# Brief: sk-04s.13

## This build
- Ticket: sk-04s.13
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.13-stricter-steps on feat/sk-04s.13-stricter-steps
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.13-stricter-steps
- Base: bc0aa6f79599d966dd02cac2bf32f2a2de80a5d2
- Report: ~/dev/utils/skills/builds/sk-04s.13/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
At the before-PR and after-merge step points, close-out runs the custom steps from both the build's saved copy and the project's current settings: a step added after launch runs too, and a step on both sides runs the saved command (sk-04s.13, docket spec decision 38).


## Read first
- `docket show sk-04s.13`.
- Decision 38 in `~/dev/utils/docket/docs/specs/project-settings.md` (line ~100): at merge each setting takes the stricter of the copy and the current rules, and lists take both sides together.
- `docket settings show --json` in this checkout: `custom_steps` is the current list (`version` 1). Run it to see the shape.
- sk-04s.5's code, now on main: `launch.py` `rule_copy`, `copy_custom_steps`, `keep_custom_steps` (`builds/<t>/custom-steps.json`), and the step points in `closeout.py` that run them.


## Tickets
sk-04s.13

## Skills
- `tdd` at the closeout step points with a fake docket:
  - a step added after launch runs at merge;
  - a step whose command changed after launch runs the saved command, once;
  - a step removed after launch still runs (saved side);
  - docket failing, an unknown command, bad JSON or another version at merge → only the saved steps run, and close-out prints that it couldn't check current settings;
  - no saved copy, or a project not on settings → behaviour unchanged.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Custom steps are a list, so the rule is a union: the saved copy's steps, then current steps whose name isn't in the copy. Same name → the saved command. Don't invent strictness rules for any other setting here.
- If docket answers but the current list can't be read, run the saved steps and say so. Never fail the merge only because current settings were unreadable.


## Scope and boundaries
- **Allowed:** `closeout.py` step points and a small reader for current custom steps, tests, one sentence in `skills/dispatch/closeout.md`. The owner's Go on the project-settings epic covers this `closeout.py` change.
- **Off limits:** `launch.py` saving at launch (sk-04s.5), `factory/`, `factory.yaml`, `loop_record.py`, docket.
- **Sibling work:** sk-xr6.119 (building now) changes `closeout.py`'s picture push. Approved PRs regating now: sk-04s.8 to .12, .14, .15 and sk-0kq.13, .14, .18, sk-xr6.115 to .117, several touching `closeout.py`. Keep the change local.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above is covered by a test.
- Gates, run with `closeout.py gate sk-04s.13 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.13 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.13 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.13-stricter-steps. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
