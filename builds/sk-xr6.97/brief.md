# Brief: sk-xr6.97

## This build
- Ticket: sk-xr6.97
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.97-round-model on fix/sk-xr6.97-round-model
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.97-round-model
- Base: ed2d5639328d6147f52ae8ffe5bf777f3611db92
- Report: ~/dev/utils/skills/builds/sk-xr6.97/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
`launch.py round <ticket> --model <spec> --from <file>` starts the next fix round on the chosen model and harness. A stale `step_up` grant no longer blocks a round that ends up not stepping up (sk-xr6.97). The real case is docket-ys4: the owner said to relaunch fix round 6 in Claude Code, and every path refused. The ticket body quotes the refusals.


## Read first
- `docket show sk-xr6.97`, in the main checkout.
- `AGENTS.md` in the worktree.
- `skills/dispatch/scripts/launch.py`:
  - the `round` subparser and `main()` branch;
  - in `start()`, the `resuming` model selection: `stuck` / `fable_step` / `step_up` / `switch_round_model`, around the "stuck-review target … is limited" print;
  - the `job = 'step_up' if fable_step or step_up else 'fix_round'` line;
  - `require_grant` and `grant_for`;
  - how `restart --model` validates its spec (`fallback.valid`, `check_provider`) and how a harness change opens a new session (stuck switch, `claude_command`, `codex` and `agy` branches).
- `skills/dispatch/models.md`: fix rounds, stuck-review, step-up, harness change.


## Tickets
sk-xr6.97

## Skills
- Use `tdd` at the `launch.py` CLI seam (`test_launch.py`). The first red test: a reported Pi build whose terminal is gone, with `round --model claude:claude-sonnet-5-5`, starts a Claude Code session in the worktree with the round brief, and logs the switch.
- Use `verify-factory-stage-log` if a `factory_step`/`factory_event` call changes.


## Decisions already made
- **`--model` validation:** validate like `restart --model`. An explicit `--model` wins over stuck-review and step-up for that round, as `model is None` already gates them. The harness may change; a change opens a new session in the same worktree and Herdr space.
- **`--model` and limits:** a limited explicit model is refused, as `restart` does, rather than silently swapped.
- **The grant:** when the computed job is `fix_round` and the live grant is `step_up` for the same ticket, redeem the `step_up` grant and print one line saying so. Don't widen it to other job pairs.
- **Docket:** no change.


## Scope and boundaries
- **Allowed:** `launch.py` (the round model option and grant handling), `models.md`, `test_launch.py`.
- **Off limits:** `factory/factory.yaml`, docket, `restart`'s untouched-build rule, and selection when `--model` is absent.
- **Sibling work:**
  - sk-78y is building and changes `claude_command` (`--autocompact`).
  - PR 358 (sk-xr6.94, `launch.py` fallback `claude-limit`) and PR 359 (sk-xr6.95, `closeout.py`) are approved and merging.

  Keep `launch.py` changes local to round selection and grants.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp` and `--gate-timeout 5400`, one full suite at a time; focused tests with `nice -n 19`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Tests:
  - `round --model claude:…` on a reported build with no live terminal starts Claude Code and sends the round;
  - `round --model` on the same harness switches the model as stuck-review does;
  - a limited `--model` is refused;
  - a `step_up` grant is redeemed for a `fix_round`;
  - selection without `--model` is unchanged.
- `models.md` names `round --model`.
- These gates pass:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.97 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.97-round-model. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
