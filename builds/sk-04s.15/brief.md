# Brief: sk-04s.15

## This build
- Ticket: sk-04s.15
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.15-model-defaults on feat/sk-04s.15-model-defaults
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.15-model-defaults
- Base: de83781e4eac77ef8a3237db87fcc8b3f8291e67
- Report: ~/dev/utils/skills/builds/sk-04s.15/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
New builds, coordinators and chats start on the models the owner picks on docket's Model defaults page, read from `docket model-defaults show --json` (`next.*.model.id`), instead of defaults written in skills files (sk-04s.15).


## Read first
- `docket show sk-04s.15`: the shape note is authoritative. v1 has `saved.{builds,coordinators,chats}` and `next.{builds,coordinators,owner_chat,issue_chat}`. Each has `status` (available|limited|missing) and a `model`, which is null when no permitted fallback can start. Launch from `next.*.model.id`, never from `saved`, and re-read just before launch.
- docket's merged PR: `git -C ~/dev/utils/docket show origin/main:builds/docket-n0r.15/pr.md` and the CLI source on docket's main for the exact JSON. The installed docket doesn't have the command yet ("unknown command"); that must give today's behaviour.
- `skills/dispatch/scripts/launch.py` model selection (`available_model`, `go`/`prepare`/`start`, `--complex`), `skills/dispatch/scripts/coordinator-start` and its tests, `skills/dispatch/models.md`.


## Tickets
sk-04s.15

## Skills
- `tdd` with a fake docket answering v1:
  - an unpinned ordinary build starts on `next.builds.model.id`;
  - project and global coordinators start on `next.coordinators.model.id`, owner chat on `next.owner_chat.model.id`, issue chat on `next.issue_chat.model.id`;
  - `model: null`, an unknown command, a nonzero exit, bad JSON or an unknown version → today's behaviour (the factory builder, or today's refusal);
  - `--model`, `--complex` and stuck-review or step-up rounds still win; running sessions and fix rounds keep their model.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- The docket default replaces only the baseline (today's factory builder or coordinator-start default). Everything that already overrides that baseline still overrides it.
- docket's resolver already applies dispatch's limits and fallback order, so don't re-filter `next.*`. Only a null model falls back to today's path.
- sk-0kq.18 (reviewed, not merged) adds a per-ticket Jev model pick that wins over the baseline. Put the docket read where the baseline is chosen, in one small function, so sk-0kq.18's pick layers on top when the two merge.


## Scope and boundaries
- **Allowed:** `launch.py` baseline model choice, `coordinator-start`, `skills/dispatch/models.md` (a short paragraph on where defaults come from), tests.
- **Off limits:** `closeout.py`, `loop_record.py`, `factory/`, `factory.yaml` (foreman-protected until the runner update), docket, fallback for running builds.
- **Sibling work waiting to publish:** sk-0kq.13, sk-0kq.14 and sk-0kq.18 touch launch.py model selection and models.md. sk-ax0.12 moves harness code (including `available_model`) into `harness/` and publishes last. Keep the change small and local.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above is covered by a test, and with no docket answer every launch path behaves exactly as on main.
- Gates, run with `closeout.py gate sk-04s.15 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.15 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.15 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.15-model-defaults. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
