# Brief: sk-xr6.99

## This build
- Ticket: sk-xr6.99
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.99-tla-drift on fix/sk-xr6.99-tla-drift
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.99-tla-drift
- Base: 576e02359d4366f193b2035b46db683c465afcb3
- Report: ~/dev/utils/skills/builds/sk-xr6.99/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Running `python3 .claude/skills/verify-factory-stage-log/check.py` leaves the checkout clean every time (sk-xr6.99). sk-78y saw it rewrite the committed `FactoryTables.tla` without the `(<<"startup fallback", "prepare">> :> <<"build">>)` row on some runs and not others, leaving the tree dirty after gates.


## Read first
- `docket show sk-xr6.99`, in the main checkout.
- `AGENTS.md` in the worktree.
- `.claude/skills/verify-factory-stage-log/`: `SKILL.md`, `check.py` (where it reads `factory/factory.yaml` and `FACTORY_STEPS` from `launch.py`, and where it writes `FactoryTables.tla`), `mutants.py` (it may write the file too), and the committed `FactoryTables.tla`.
- `skills/dispatch/scripts/launch.py` `FACTORY_STEPS`: the "startup fallback" step, and whether it is defined conditionally or from imported state.
- `builds/sk-78y/report.md` in the main checkout (the drift note) and `builds/sk-78y/gate-fail-1.log`, read-only.


## Tickets
sk-xr6.99

## Skills
- Use `diagnosing-bugs`: reproduce first. Run the check in a scratch copy several times, and with `mutants.py` before and after it. Find what makes the row appear or disappear: input order, a mutant leaving a modified copy behind, an environment-dependent import, or a stale cache. State the cause with evidence before fixing.
- Use `tdd` at the seam the cause points to. For example, a test that two runs, or a run after `mutants.py`, produce the same file.
- Use `verify-factory-stage-log`: rerun its check and mutants after the fix.


## Decisions already made
- **Determinism first:** fix what makes the output vary.
- **The committed file:** after the fix, either keep it committed and byte-identical to what the check writes, or move the generated file out of the tracked tree (a temp folder or `.gitignore`). Pick whichever keeps the check readable and the tree clean, and say why in the report.
- **The row:** don't hand-edit the committed row. It must come from the generator.


## Scope and boundaries
- **Allowed:** `.claude/skills/verify-factory-stage-log/` (check, mutants, SKILL and the generated file) and its tests. Change `launch.py` `FACTORY_STEPS` only if the cause is there, and say so.
- **Off limits:** the `factory/factory.yaml` stage graph, and dispatch behaviour.
- **Sibling work:**
  - sk-nrc and sk-dvd are building.
  - sk-xr6.95, sk-xr6.98 and sk-78y are publishing or merging; they touch `launch.py` and `closeout.py`.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp` and `--gate-timeout 5400`, one full suite at a time; focused tests with `nice -n 19`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The cause is stated, with the commands that show it.
- Checks:
  - two runs of `check.py` on a clean checkout leave `git status --short` empty;
  - a run after `mutants.py` does too;
  - a test pins this.
- These gates pass:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.99 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.99-tla-drift. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
