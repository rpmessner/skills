# Brief: sk-dvd

## This build
- Ticket: sk-dvd
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-dvd-map-owner-step on fix/sk-dvd-map-owner-step
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-dvd-map-owner-step
- Base: ff0b51707883c408ac4204fee6842ea3036394e7
- Report: ~/dev/utils/skills/builds/sk-dvd/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
When a planning map's next unblocked ticket needs a live talk with the owner (a `wayfinder:grilling` or `wayfinder:prototype` ticket, or an owner task), docket shows one owner step naming the chat tab to open and what to say (sk-dvd). On 2026-12-24 the owner said "I have zero cards for form engine": fe-b01.4, a grilling ticket, was the only thing moving that project and was asked for only in chat.


## Read first
- `docket show sk-dvd`, in the main checkout: its four How-to-check items.
- `AGENTS.md` and `catalog.toml` in the worktree.
- `skills/wayfinder/SKILL.md` and `skills/wayfinder/agents/`: how a map session picks the next ticket, and how HITL tickets (grilling, prototype, owner task) are run.
- `skills/dispatch/go-queue.md` line ~20: map pickups are worked by the map session, and coordinators don't launch, hold or count them.
- `skills/dispatch/scripts/ask.py step` (single-ask rules: one open ask per ticket; `--then`; `--machine` with `--run`), and `docket step` (create, done, withdraw).
- `skills/orient/SKILL.md` (Needs you, Frontier and map rows) for the "map ticket waits on the owner with no card" line.


## Tickets
sk-dvd

## Skills
- Use `writing-for-agents` for the wayfinder and orient text.
- Use `tdd` for any script change, for example a helper that files or withdraws the map step, or a check `orient` runs. Tests use a fake docket, as `test_ask.py` and `test_go_state.py` do.


## Decisions already made
- **Who files:** the map session (wayfinder) owns the card, through `ask.py step` on the map ticket. Coordinators still don't launch, hold or count map pickups.
- **Card content:** the instruction names the chat tab and what to say. `--then` says what the map session does next.
- **One card:** at most one open step per map ticket. Mark it done when the conversation starts; withdraw it when the ticket closes or the next ticket changes.
- **Research:** a research ticket files no step.
- **Orient:** a read-only line under Needs you for a map ticket waiting on the owner with no card. Orient files nothing.


## Scope and boundaries
- **Allowed:**
  - `skills/wayfinder/` and `skills/orient/SKILL.md`;
  - `skills/dispatch/go-queue.md`, one line pointing to wayfinder;
  - a small helper in `skills/dispatch/scripts/` if needed, with tests.
- **Off limits:** docket, dispatch launch and closeout behaviour, and form-engine.
- **Sibling work:** sk-78y and sk-nrc are building, and sk-zss.7, sk-xr6.98 and sk-xr6.95 are publishing. None touch wayfinder or orient.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp` and `--gate-timeout 5400`, one full suite at a time; focused tests with `nice -n 19`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- wayfinder files exactly one step for a HITL next ticket, closes or withdraws it at the right times, and files none for research. Tests cover this if a helper exists; otherwise the steps are written in the skill text.
- orient's Needs you names a map ticket waiting on the owner with no card.
- `python3 scripts/check.py` passes, including the always-on description budget.
- These gates pass:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-dvd --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-dvd-map-owner-step. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
