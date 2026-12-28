# Brief: sk-6r4.2

## This build
- Ticket: sk-6r4.2
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-6r4.2-docs-only-gates on feat/sk-6r4.2-docs-only-gates
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-6r4.2-docs-only-gates
- Base: c584dd9c7cc887d00987d4f1a86e8efc8c7351ca
- Report: ~/dev/utils/skills/builds/sk-6r4.2/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
A pull request whose diff against the current base touches only a project's declared document paths runs only that project's document checks in `gate`, `publish` and `regate`. The receipt says so. Any other path brings back the full gates (sk-6r4.2, epic sk-6r4).


## Read first
- `docket show sk-6r4.2` and `docket show sk-6r4`: the Details checklist is the spec.
- `skills/dispatch/scripts/closeout.py`: `gate`, `publish`, `regate`, `gate_record` and `require_gates`, and how the project's closeout config is read (`.agents/closeout.toml`). `skills/dispatch/closeout.md`: the merge-order line about "a docs-only regate with a single cheap gate", which regate doesn't do today.


## Tickets
sk-6r4.2

## Skills
- `tdd` at the `closeout.py` CLI with the existing fakes:
  - a docs-only diff runs only the declared document checks, and the receipt marks it;
  - one code line brings back the full gates;
  - no declaration runs everything;
  - a path that tests read (inside a declared document path but used by tests) is not a document;
  - the choice comes from the diff against the current base, never from the build's report.
- `verify-merge-approval` if the gate record or `require_gates` changes.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- The project declares its document paths and document checks in its closeout config. No declaration means full gates. Put this repo's declaration in `.agents/closeout.toml`. Keep `tickets/`, `docs/`, research notes and `builds/` reports as documents. `scripts/check.py` must still run if `catalog.toml` or a SKILL.md changes, so skill files are not documents here.
- How a project marks paths tests read is your call (for example an exclude list). Keep it simple and declared, not guessed.
- Approval is unchanged: the pinned head still needs the owner's Approve where it does today.
- The owner's Go on this ticket covers editing `closeout.py` and `.agents/closeout.toml` (protected under the pause plan). The owner approves the PR.


## Scope and boundaries
- **Allowed:** `closeout.py` gate selection and receipt, `.agents/closeout.toml`, `closeout.md`, tests, and the verify-merge-approval model if the receipt shape changes.
- **Off limits:** the gate commands, docket, factory.yaml and `launch.py`.
- **Sibling builds:** sk-6r4.1 (combined queue runs), running now, edits `closeout.py` `queue` and `regate`. Keep your change in gate selection and coordinate through the coordinator if you must touch the same lines. Other approved PRs touch `closeout.py` and `test_closeout.py`. Keep edits local.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Every checklist item in the ticket's Details holds, with a test each.
- Gates, run with `closeout.py gate sk-6r4.2 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.2 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.2 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-6r4.2-docs-only-gates. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
