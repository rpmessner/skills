# Brief: sk-nrc

## This build
- Ticket: sk-nrc
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-nrc-tmp-caches on fix/sk-nrc-tmp-caches
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-nrc-tmp-caches
- Base: ff0b51707883c408ac4204fee6842ea3036394e7
- Report: ~/dev/utils/skills/builds/sk-nrc/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Finished builds no longer fill `/tmp`, so agents don't all stop at once with "Disk quota exceeded" (sk-nrc). On 2026-12-24, around 2:35–2:55 PM, every coordinator and build stopped. `/tmp` (a 31 GB in-memory filesystem, with a user quota at 80%) was full, mostly from four leftover cargo `target` folders of about 5 GB each in Claude Code scratchpads. The shell guard needs a temp file before every command, so even `df` and cleanup were refused.


## This round
Review findings:

1. **Important (Risk/Spec): retire could delete another session's caches.**
   - **What's wrong:** `session_scratchpads` regex-scans the whole transcript for `"scratchpadDirectory": "…"`. A transcript also holds text the session read or printed: tool results, other transcripts, reports, probes. A quoted path from another session would match, and retire would remove that session's tagged caches. That breaks "never another session's scratch".
   - **Where the field really lives:** Claude Code writes it as a structured field. In the coordinator's transcript, every real value is at `attachment.snapshot.scratchpadDirectory` (13 records). The same text also appears in 4 other lines as plain mentions.
   - **Fix:** parse each JSONL line as JSON, and take only `rec["attachment"]["snapshot"]["scratchpadDirectory"]` from records whose `sessionId`, if present, equals the session being retired. Skip unparseable lines. Keep the `CLAUDE_SCRATCHPAD` fullmatch.
   - **Test:** a transcript where a tool result or message text quotes another session's `"scratchpadDirectory": "/tmp/claude-…/s/<other>/scratchpad"` (with a tagged cache there) leaves that other scratchpad untouched, and the session's own structured scratchpad is cleaned.
2. **Minor: name the wake item.** Add `tmp_pressure` to the wake-up list in `skills/dispatch/SKILL.md` (now in scope), next to the other wake items, in one short clause.
3. **Minor: test the held-cache paths you can't reach today.** Add a test for the exe/maps held-path branch, using a fake `/proc` reader, if `open_paths` can take one without a large refactor. Otherwise say so in the report.

Rerun the focused tests, then the gates through `closeout.py gate` with `--gate-timeout 5400`, and send the report.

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
