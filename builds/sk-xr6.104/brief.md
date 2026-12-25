# Brief: sk-xr6.104

## This build
- Ticket: sk-xr6.104
- Coordinator: Herdr terminal t80b
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.104-runner-drive on feat/sk-xr6.104-runner-drive
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.104-runner-drive
- Base: afbb56ef8c9948ab380294e234ecae7d11047379
- Report: ~/dev/utils/skills/builds/sk-xr6.104/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Add `runner: drive` under `x-house` in `.factory/imports/house.yaml`, so foreman's runner drives the skills go queue whenever no skills coordinator is live (sk-xr6.104, for foreman's fm-0v5.11).


## Read first
- `docket show sk-xr6.104`; `.factory/imports/house.yaml`.
- `docs/specs/factory-runner.md`: decisions 26 and 35, and the workers section.
- `scripts/check_factory.py` (how `house.yaml` and `x-house` keys are validated), `skills/dispatch/scripts/repo_factory.py`, and `launch.py worker`.
- Foreman's runner (read-only, `~/dev/utils/foreman`): where it reads `x-house.runner` and which workers it starts with `launch.py worker`.


## Tickets
sk-xr6.104

## Skills
- `tdd`. If `check.py` rejects the key, add the key to its accepted `x-house` schema with a test first, then the `house.yaml` line.


## Decisions already made
- The value is `drive`, and a missing key means watch (decision 35).
- **workers.include:** today it lists `coordinator` and `builder`. Find out from `launch.py worker` and foreman's runner whether skills must list `briefer`, `reviewer`, `writer`, `presenter`, `answerer`, `recovery` and `follow-up` for the runner to start them. Add them if needed, with the evidence in the report.
- If either check blocks, stop and report it, so I can tell the foreman coordinator (t807).


## Scope and boundaries
- **Allowed:** `.factory/imports/house.yaml`; `scripts/check_factory.py` and its tests, only if the key needs accepting.
- **Off limits:** `factory/factory.yaml`, foreman's repo (read-only), coordinator procedures.
- **Sibling work:** sk-xr6.103 (test env setup), sk-gmv.3's publish (scores), sk-xr6.95's fix round, PR 366 and sk-78y.
- Run gates with `XDG_STATE_HOME` unset (a known test leak, sk-xr6.103).


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- `python3 scripts/check.py` accepts the key, and `python3 skills/dispatch/scripts/repo_factory.py` prints it.
- The `workers.include` answer is in the report with evidence.
- Gates, run with `env -u XDG_STATE_HOME closeout.py gate sk-xr6.104 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.104 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.104-runner-drive. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
