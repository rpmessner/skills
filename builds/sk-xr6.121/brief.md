# Brief: sk-xr6.121

## This build
- Ticket: sk-xr6.121
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.121-grant-notices on feat/sk-xr6.121-grant-notices
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.121-grant-notices
- Base: 97cb0fd6086c79b64ff79ce9b594e14e9e630be3
- Report: ~/dev/utils/skills/builds/sk-xr6.121/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
Each slot grant leaves a trail in docket. When the coordinator's `go-state.py --grants` returns a grant, that's recorded. Each launcher attempt or refusal before redemption is recorded too. A grant never read shows no read record (sk-xr6.121).


## Read first
- `docket show sk-xr6.121`: the notes have the command and its results, from docket's coordinator.
- `skills/dispatch/scripts/go-state.py` (`--grants`) and `launch.py` slot redemption (`go`, `round`, and where a grant is redeemed or refused). `skills/dispatch/go-queue.md` → Slots.
- docket's command, from docket-nwi.67 (merged): `docket slot notice <grant-id> --result <delivered|refused|failed|not-routed|uncertain|read|launch-attempted|launch-refused> [--json]`. It returns `{grant_id, result, at}`, exits 2 on an unknown grant or result, works outside a checkout, and can still be recorded after expiry or redemption. Events show as `grant_notices[]` in `docket capacity report --json`.


## Tickets
sk-xr6.121

## Skills
- `tdd` at the `go-state.py --grants` and `launch.py` CLIs with the existing docket fakes:
  - a fake grant read by go-state records `read` once per read;
  - a refused launch records `launch-refused`;
  - a later redemption records `launch-attempted`;
  - every record carries the grant ID;
  - a grant never read has no `read` record.
- **Installed docket lacks the command:** `docket slot notice` is not on this machine yet. It says `unknown command 'notice'`, because docket's updater is waiting on the launcher's contract version 2 (sk-vew). So recording is best effort. On docket's unknown-command refusal, skip quietly. Never fail a wake or a launch because a notice couldn't be recorded. Any other failure warns once on stderr and goes on.
- To test against the real command, build a candidate docket from docket's main in a scratch checkout under `/var/tmp/sk-xr6.121/`. Never replace the installed docket.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Records go through docket (`slot notice`), not files.
- Record only what dispatch itself sees: `read`, `launch-attempted` and `launch-refused`. Record `delivered`, `refused`, `failed`, `not-routed` or `uncertain` only if dispatch sends the grant notice itself. If it doesn't (docket routes it), leave those to docket and say so in the report.
- The ten-minute expiry and how grants are issued don't change.


## Scope and boundaries
- **Allowed:** `go-state.py`, `launch.py` slot paths, `docket_contract.py` (declare the command as optional), `go-queue.md`, tests.
- **Off limits:** `closeout.py`, docket, `factory.yaml` and the worker files.
- **Sibling builds:** sk-0kq.18 (fix round, running) edits `launch.py` model selection, so keep to the slot code. sk-vew (docket contract v2) will later move refusal matching to codes. Use one small helper for the unknown-command check that sk-vew can switch.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Every case above has a test, and one run against a candidate docket shows the events in `docket capacity report --json`'s `grant_notices[]`.
- Gates, run with `closeout.py gate sk-xr6.121 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.121 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.121 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.121-grant-notices. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
