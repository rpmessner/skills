# Brief: sk-6r4.5

## This build
- Ticket: sk-6r4.5
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-6r4.5-gate-preflight on feat/sk-6r4.5-gate-preflight
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-6r4.5-gate-preflight
- Base: 03cb231e47213be7c738b73fec8695fcb15d24d2
- Report: ~/dev/utils/skills/builds/sk-6r4.5/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
A project's declared cheap checks (format, lint) run before `gate`, `publish` or `regate` asks for a gate slot. A failure exits in seconds with its log and never queues. The full gate still runs them inside the slot (sk-6r4.5, epic sk-6r4).


## Read first
- `docket show sk-6r4.5`.
- `skills/dispatch/scripts/closeout.py`:
  - `run_gates`, `run_gate` and gate admission (where the slot is asked for);
  - `gates()`;
  - `regate`;
  - how `[document_gates]` is read from the base commit's `.agents/closeout.toml` (`document_gate_policy`), and `check_install`, which must keep tolerating other sections.
- `skills/dispatch/brief-template.md` and `launch.md` (Done when), and `closeout.md`.


## Tickets
sk-6r4.5

## Skills
- `tdd` at the `closeout.py gate` and `publish` CLI with the existing fakes and slot fake:
  - a failing declared preflight exits fast, with the log, no queue entry and no receipt;
  - a passing preflight queues and runs as today, and the receipt lists what ran in preflight;
  - no declaration changes nothing;
  - regate also runs preflight first;
  - the declaration comes from the base commit, never the PR, as `[document_gates]` does;
  - `check_install` ignores `[gate_preflight]`.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Declaration: `[gate_preflight] commands = ["…"]` in `.agents/closeout.toml`, read from the base commit. Non-empty strings only.
- Preflight runs in the worktree (for regate, the merged trial tree) with the same environment as gates, under `nice`, outside the slot. It doesn't replace any gate.
- A docs-only run (sk-6r4.2) runs preflight only if a command is also among its document commands. Keep it simple: skip preflight for docs-only runs.
- Brief template: add a Done when line telling builds to run the project's preflight commands before the final gate.


## Scope and boundaries
- **Allowed:** `closeout.py` gate entry points and config reading, `brief-template.md`, `launch.md`, `closeout.md`, tests. Add this repo's own `[gate_preflight]` only if a cheap check exists (`python3 scripts/check.py` is about a minute; fine).
- **Off limits:** the slot helper's queue, gate commands, docket, factory.yaml, and the merge queue logic.
- **Sibling builds:** sk-6r4.4 (running) edits `closeout.py` queue candidates. Waiting to merge: sk-6r4.3 (gate supervision in `run_gate` and `capture_gate`), sk-04s.16, sk-04s.19 and sk-xr6.122. Keep the preflight call at the entry, before `run_gates`, and stay out of `run_gate`'s internals.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above has a test.
- Gates, run with `closeout.py gate sk-6r4.5 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.5 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.5 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-6r4.5-gate-preflight. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
