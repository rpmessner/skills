# Brief: sk-nrc

## This build
- Ticket: sk-nrc
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-nrc-tmp-caches on fix/sk-nrc-tmp-caches
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-nrc-tmp-caches
- Base: ff0b51707883c408ac4204fee6842ea3036394e7
- Report: ~/dev/utils/skills/builds/sk-nrc/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Finished builds no longer fill `/tmp`, so agents don't all stop at once with "Disk quota exceeded" (sk-nrc). On 2026-12-24, around 2:35–2:55 PM, every coordinator and build stopped. `/tmp` (a 31 GB in-memory filesystem, with a user quota at 80%) was full, mostly from four leftover cargo `target` folders of about 5 GB each in Claude Code scratchpads. The shell guard needs a temp file before every command, so even `df` and cleanup were refused.


## Read first
- `docket show sk-nrc`, in the main checkout: its three How-to-check items.
- `AGENTS.md` in the worktree.
- `skills/dispatch/scripts/closeout.py` `retire`: what it removes today (worktree, terminals, previews, branches; not scratchpad contents) and where it learns a build's paths and session.
- `skills/dispatch/scripts/launch.py`: how a build's harness session is recorded (Claude Code `--session-id`, Pi sessions). Claude Code's per-session scratchpad is under `$CLAUDE_CODE_TMPDIR` or `/tmp/claude-<uid>/…`. Probe the real layout on this machine with a throwaway session before relying on it.
- The build standing rules and brief template in `skills/dispatch/` (where "before pictures" or second-copy compiles are suggested).
- `go-state.py` and its wake items, for where a "`/tmp` near quota" item would fit.


## Tickets
sk-nrc

## Skills
- Use `tdd` at the CLI seams: `test_closeout.py` (retire removes cache folders marked with `CACHEDIR.TAG` under the build's own scratch folder, and keeps everything else) and `test_go_state.py` (or wherever the warning is raised).
- Use `diagnosing-bugs` only if the scratchpad layout differs from what's expected.


## Decisions already made
- **What retire removes:** only directories carrying a valid `CACHEDIR.TAG` (the spec's signature line), and only inside scratch folders that belong to the retired build's own sessions. Never another session's, never outside them. Pictures, logs, notes and anything held open by a running process stay.
- **Where builds compile:** build guidance tells a build that compiles a second copy, for example for before pictures, to put the output under its worktree or `/var/tmp`, not under `/tmp`.
- **The warning:** when `/tmp` passes a threshold (say 70% of its quota or size), the coordinator gets a wake item naming the largest folders while commands still work. It reads, and never deletes.
- **Dotfiles:** the shell guard's temp-file need belongs to dotfiles and is out of scope. Mention it in the report as a follow-up for the dotfiles coordinator.


## Scope and boundaries
- **Allowed:**
  - `closeout.py` (retire cleanup);
  - `go-state.py` or the recheck path (the warning);
  - build standing rules and the brief template;
  - their tests;
  - `closeout.md` and `go-queue.md` lines.
- **Off limits:** dotfiles hooks, docket, other sessions' scratch, and anything outside a retired build's own scratch.
- **Sibling work:** sk-78y (building), sk-xr6.98 (reported) and sk-zss.7 (publishing) touch `launch.py` and `closeout.py`. Keep changes local.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp` and `--gate-timeout 5400`, one full suite at a time; focused tests with `nice -n 19`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Tests:
  - retire removes `CACHEDIR.TAG` folders in the build's own scratch and nothing else;
  - it skips a folder a live process holds;
  - it never touches another session's scratch;
  - the near-quota warning fires and names the largest folders.
- The build guidance names where second-copy compiles go.
- These gates pass:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-nrc --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-nrc-tmp-caches. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
