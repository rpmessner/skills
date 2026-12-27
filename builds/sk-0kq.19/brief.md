# Brief: sk-0kq.19

## This build
- Ticket: sk-0kq.19
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-0kq.19-conflict-round on fix/sk-0kq.19-conflict-round
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-0kq.19-conflict-round
- Base: 0f939785d4583ce6ca92acf72df10ea3f36613d6
- Report: ~/dev/utils/skills/builds/sk-0kq.19/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
A fix round sent only because a tip merge at publish hit a conflict keeps the build's recorded model. It never triggers the step-up to the top tier (sk-0kq.19).


## Read first
- `docket show sk-0kq.19`.
- `skills/dispatch/scripts/closeout.py`: `tip_merge_round` (calls `launch.py round <ticket> --from <findings>` with no `--model`) and `gate_tip_merge`.
- `skills/dispatch/scripts/launch.py` `round`: the step-up condition (`step_up = resuming and model is None and not stuck and recorded_spec == house['step_from'] and Fix rounds >= step_at`), the `job` choice (`fix_round` vs `step_up`) and how `--model` is handled (`requested_switch`).
- `skills/dispatch/models.md`: the step-up and Top tier paragraphs.


## Tickets
sk-0kq.19

## Skills
- `tdd` at `closeout.py` `tip_merge_round` and/or `launch.py round` with the existing fakes:
  - a build on `step_from` with Fix rounds at `step_at - 1` gets a tip-merge conflict → the round stays on the recorded model, logs no step-up and asks for a `fix_round` grant, not `step_up`;
  - a review round at the same count still steps up as today;
  - a stuck review still behaves as today.
- Pick the smallest correct mechanism and say why in the report:
  - (a) `tip_merge_round` passes the recorded model, if `round --model <same model>` doesn't count as a switch or ask for a different grant;
  - (b) an explicit flag on `round` (for example `--conflict`) that skips the step-up.
- Run `verify-factory-stage-log` if the round's stage events or `factory_step` calls change.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- The owner's rule: top tier only with a logged reason, and round 2 stays on Sol unless it's the same problem. A merge conflict is never that reason.
- The round still counts as a fix round in loop.md. Only the step-up is skipped.


## Scope and boundaries
- **Allowed:** `closeout.py` `tip_merge_round`, `launch.py` `round` (step-up decision only), `skills/dispatch/models.md` (one sentence), tests. The owner gave this ticket Go, which overrides the protected-file pause for `closeout.py`.
- **Off limits:** `factory/`, `loop_record.py`, `factory.yaml`, docket, the step-up target and threshold values.
- **Sibling work running now:** sk-ax0.12 (reviewed, publishes last) moves harness code out of launch.py into `harness/`. sk-0kq.13, sk-0kq.14 and sk-0kq.18 (reviewed, waiting to publish) touch launch.py model selection and models.md. Keep the change small and local to the step-up decision so it carries over.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The cases above are covered by tests, and review rounds behave exactly as on main.
- Gates, run with `closeout.py gate sk-0kq.19 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.19 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.19 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-0kq.19-conflict-round. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
