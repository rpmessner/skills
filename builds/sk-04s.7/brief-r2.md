# Brief: sk-04s.7

## This build
- Ticket: sk-04s.7
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.7-settings-start on feat/sk-04s.7-settings-start
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.7-settings-start
- Base: 06ffe736f6bb1dbd9e92ddd29d26c10aca8805e4
- Report: ~/dev/utils/skills/builds/sk-04s.7/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
In a project that follows settings, a ticket docket lets start on its own (`"started_by": "settings"` in `docket ready`/`docket show` JSON) is startable for go-state and the slot ranker, and is labelled "started by settings", never "Go" (sk-04s.7).


## This round
Review (`builds/sk-04s.7/review.md`), two Important items:
1. **Don't sidestep the contract check.** Read `started_by` inside the existing `ready --go` loop, with no second `docket ready --go` call, and add `started_by` to `LAUNCHER_FIELDS` in `docket_contract.py`. The coordinator asked docket's coordinator to declare `started_by` in `docket contract --json`; until that ships, the contract test fails on the installed docket, which is expected. Note it in the report. The coordinator holds publish until docket's declaration lands.
2. **A launch must not fail on a label.** In `prepare_build`, take `started_by` from the ready row launch already reads if you can. If a `docket show` call stays, any failure (missing command, error, bad JSON) falls back to the reason "Go ticket selected". TDD the failure path.
Rerun all eight gates with `closeout.py gate` at the new tip. If gate 5 fails only on the contract test because the installed docket lacks the declaration, record that in the report with the failing test name, and don't work around it.

## Read first
- `docket show sk-04s.7`.
- Docket's field, from source on its main branch (docket-n0r.4, merged): `rg -n "started_by" ~/dev/utils/docket/crates` and its `skill.txt` lines. The installed `docket` may be older: test with fake docket JSON as `test_go_state.py` does. Never rebuild or install docket.
- `skills/dispatch/scripts/go-state.py` (where it reads `go` and `go_from`: the queue, `go_outside_queue`, the board), `launch.py` (`prepare_slot` and slot ranking), `skills/dispatch/go-queue.md`.
- `~/.claude/hooks/stalled-go.py` and `recorded-asks.py`: read only.


## Tickets
sk-04s.7

## Skills
- `tdd` with fake `docket ready --go --json` output:
  - a `started_by: settings` ticket with no `go`/`go_from` is listed as startable and labelled settings;
  - the slot ranker picks it;
  - no output says "Go" for it;
  - tickets with an owner Go behave as today.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- The field is read only from docket's answer; dispatch never infers it.
- If the hooks need the same change, report it for a dotfiles ticket; don't edit dotfiles.


## Scope and boundaries
- **Allowed:** `go-state.py`, `launch.py` (slot ranking only), their tests, `go-queue.md`.
- **Off limits:** docket, dotfiles hooks, foreman.
- **Sibling work running now:** sk-xr6.113 (go-state.py: a /tmp-check knob and `test_go_state.run_script`'s env — keep clear of `tmp_pressure`), sk-04s.5, sk-04s.8, sk-04s.9, sk-04s.11, sk-xr6.114 (close-out and factory).


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- The ticket's three checks pass with fake docket output.
- Gates, run with `closeout.py gate sk-04s.7 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.7 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.7 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.7-settings-start. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
