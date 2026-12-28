# Brief: sk-c63

## This build
- Ticket: sk-c63
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-c63-one-gate-wait on feat/sk-c63-one-gate-wait
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-c63-one-gate-wait
- Base: 02e6a90ae441b3423c57cbafc8d053ae34b86ad5
- Report: ~/dev/utils/skills/builds/sk-c63/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
A build waiting on its checks waits once with a timeout that fits them, instead of waking every three minutes, and still wakes at once on a coordinator message (sk-c63).


## Read first
- `docket show sk-c63`: the Details checklist and the 2026-12-27 measurement.
- `factory/workers/builder/worker.md` line 48 (the gate wait rule) and anything else there that says `hc wait`.
- `hc --skill` and `hc wait --help`: the timeout flag, what ends a wait (child exit, an incoming message) and the default.
- Pi's bash tool timeout limit and Claude Code's Bash tool limit (600000 ms max for a foreground call). Probe Pi's limit, don't guess.


## Tickets
sk-c63

## Skills
- `writing-for-agents` for the rule wording.
- Probes in throwaway Herdr terminals:
  - `hc wait <t> --timeout N` stays up until the child exits;
  - a `hc send` to the waiting terminal ends the wait at once (or say exactly what does);
  - the longest tool-call timeout each harness accepts.
  Record commands and results in the report.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Rule shape: one `hc wait <terminal> --timeout <seconds that fit the check>` per gate run, with the tool's own timeout a little longer. If the harness caps a tool call below the check's length, use the longest allowed and say so. Don't read the gate log between waits unless a wait times out.
- The owner's Go covers editing `factory/workers/builder/worker.md` (protected under the pause plan). Keep frontmatter untouched; foreman's runner reads only frontmatter.
- The "next three builds" comparison happens after merge. The coordinator does it; not in this build.


## Scope and boundaries
- **Allowed:** `factory/workers/builder/worker.md` wait wording, and `skills/dispatch/*.md` only where it tells builds how to wait.
- **Off limits:** scripts, `factory.yaml`, frontmatter, and Herdr itself. A Herdr bug or limit goes in the report for the coordinator to pass on.
- **Sibling work:** sk-7hj (waiting to publish) edits the same worker file's Build loop and Standing rules. Change only the wait line(s).


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The rule is in place, and the probes above are recorded with results.
- Gates, run with `closeout.py gate sk-c63 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-c63 --gate-timeout 5400 --gate '<command>' ...)`, waiting on it with the rule you wrote. Report the exact command list, passing HEAD and how many waits the gate took. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-c63 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-c63-one-gate-wait. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
