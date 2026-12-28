# Brief: sk-7hj

## This build
- Ticket: sk-7hj
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-7hj-tidy-before-review on feat/sk-7hj-tidy-before-review
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-7hj-tidy-before-review
- Base: 71500a8b53f024e6266d5714a2fd179336443508
- Report: ~/dev/utils/skills/builds/sk-7hj/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
Builds tidy up before review: a simplification pass, incremental reviewable commits, and an API and documentation pass on public surface. Briefs and handoffs trust the agent more. Each of the four prompts in the ticket's Details gets one home, and other places link to it (sk-7hj).


## Read first
- `docket show sk-7hj`: the Details section is the spec, with the four prompts, where each goes and the checklist.
- `factory/workers/builder/worker.md`, `skills/code-review/references/standards-baseline.md`, `skills/implement/SKILL.md` (step 5), `skills/dispatch/launch.md` (brief writing), the briefer's rules under `factory/workers/`, and `skills/handoff/SKILL.md`.
- `principles` → laziness-protocol and boundary-discipline (link, don't repeat), and `writing-for-people` (wording rules).
- Use `writing-for-agents` for every file an agent reads.


## Tickets
sk-7hj

## Skills
- `writing-for-agents` testing on fresh sessions:
  - a diff with planted needless code (a check already guaranteed earlier, a one-use helper, a redundant test) gets smaller;
  - a clean diff is left alone ("nothing to remove");
  - a test the ticket names survives.
  Record each session and result in the report.
- `python3 scripts/check.py` for the skill catalogue and description budget.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- No history rewrites: builders plan commits up front and commit as they go. Each commit builds and passes its focused tests.
- The documentation pass covers only public functions, modules, commands and their help, and settings, in the repo's language idiom. It must not contradict the baseline's rule that comments which only narrate code are removed.
- Never remove a test or check that a ticket names.
- The owner's Go on this ticket covers editing `factory/workers/` (protected under the pause plan). The owner approves the PR.


## Scope and boundaries
- **Allowed:** the files listed in Read first, plus short links elsewhere.
- **Off limits:** `factory/factory.yaml`, stages, gates, approvals, and builder rules that came from real failures (Git, Herdr and process rules). Also scripts (`launch.py`, `closeout.py`, `loop_record.py`) and docket.
- **Foreman:** its watcher checks worker files. Run foreman's worker check if you can find it (ask the coordinator), or name in the report the update foreman needs.
- **Sibling work:** several dispatch PRs are merging and builds touch `closeout.md` and `launch.md`. Keep edits small and local.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The checklist in the ticket's Details is met, and the report has a line for each item.
- Gates, run with `closeout.py gate sk-7hj --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-7hj --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-7hj --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-7hj-tidy-before-review. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
