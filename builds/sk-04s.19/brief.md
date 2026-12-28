# Brief: sk-04s.19

## This build
- Ticket: sk-04s.19
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.19-design-skip-publish on fix/sk-04s.19-design-skip-publish
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.19-design-skip-publish
- Base: 03cb231e47213be7c738b73fec8695fcb15d24d2
- Report: ~/dev/utils/skills/builds/sk-04s.19/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
A visible build whose design step is skipped by project settings passes publish's design check, as it passes launch's. The same ticket without the skip is still refused (sk-04s.19).


## Read first
- `docket show sk-04s.19`.
- `skills/dispatch/scripts/launch.py`:
  - `check_approval` (around line 401) and its `skipped` parameter;
  - where `start` works out `skipped_design` and passes `skipped=[ticket]` (around line 2463);
  - what records that decision (loop fields, stage log `skipped` event, rule copy).
- `skills/dispatch/scripts/closeout.py` `publication_design` (around lines 612–623), which calls `check_approval(a.design, a.tickets)` with no `skipped`.
- sk-04s.9's change (design skip by settings, PR 407) for how the skip is decided and recorded.


## Tickets
sk-04s.19

## Skills
- `tdd` at the `closeout.py publish` CLI with the existing fakes:
  - a visible, design-labelled ticket skipped by settings, with `Design: None`, gets past the design check to the gates (red first, with today's 'must agree' refusal);
  - the same ticket without the skip is still refused;
  - launch and publish agree on the same inputs.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Publish works out `skipped` the same way launch does, from the same recorded decision. Share one helper rather than re-deriving it. Never trust the build's report for it.
- The owner's Go (via the sk-04s epic) covers editing `closeout.py` (protected under the pause plan). The owner approves the PR.


## Scope and boundaries
- **Allowed:** `closeout.py` `publication_design`, a shared helper in `launch.py` if needed, tests.
- **Off limits:** when design is skipped (the settings rule), factory.yaml, docket.
- **Sibling builds:** sk-6r4.3 (gate supervision in `closeout.py`) and sk-04s.16 (custom-step results in `closeout.py`) are running. sk-0kq.16 edits `launch.py` model selection. Keep to the design check.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above has a test.
- Gates, run with `closeout.py gate sk-04s.19 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.19 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.19 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.19-design-skip-publish. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
