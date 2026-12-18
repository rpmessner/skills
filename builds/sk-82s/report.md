# Report: sk-82s

## What changed

- **`skills/dispatch/scripts/loop_record.py`**:
  - Added `replace_terminal()`, `record_terminal()`, and `check_terminal()` helpers plus `loop_record.py update <ticket> --terminal <address>`.
  - Rewrites `loop.md` under its exclusive flock to replace `- Previous terminal:` and `- Terminal:` with `- Previous terminal: <old>` and `- Terminal: <new>` (keeping a single line of each so `docket doc show loop` accepts it cleanly, including across repeated resumes).
  - Validates that `--terminal` is a live `hc` address carrying `ticket=<ticket>` (excluding `role=issue-chat` and `scratch=1`) and matching the build's `Worktree` cwd, and refuses coordinator (`--self`) records.
  - Updated `apply_restarts()` so a `- Terminal:` line written after `- Restart:` takes precedence over an earlier `- Restart terminal:`.
- **`skills/dispatch/scripts/launch.py`**:
  - Added the `resume <ticket>` verb, `LIFECYCLE` transitions for `launched` / `round launched`, `find_session_id()`, and `confirm_resume()`.
  - Finds the session ID from the finished terminal's `hc read --lines 100 <previous>` output (`pi --session <id>` or `agy --conversation=<id>`), falling back when the terminal is gone to Pi's session directory (`~/.pi/agent/sessions/--<encoded-cwd>--/*.jsonl` matching `cwd`) or agy's `~/.gemini/antigravity-cli/conversation_summaries.db` (`parent_conversation_id = ''`, matching `workspace_uris`).
  - Installs the agy guard (`install_agy_guard(tree)`) and passes `--settings '{"trustedWorkspaces":[...]}' --model <model> --conversation <id> --dangerously-skip-permissions` for agy, or `pi --model <model> --session <id>` for Pi, in a new `--outlive-parent` terminal labelled `ticket=<ticket>` and `herdr.space=<build name>` (plus `scope=<own>` when scoped).
  - Records `- Previous terminal: <old>` and `- Terminal: <new>` via `loop_record.record_terminal()`, then confirms the resumed terminal reaches live `idle`/`done`/`working` status.
  - Refuses while the recorded terminal is still live, when no session ID can be found, when the project is parked, or when any build ticket has an active stop instruction. Leaves `restart` and `round` unchanged.
- **`skills/dispatch/recovery.md`** and **`skills/dispatch/launch.md`**:
  - Added one line each directing coordinators to resume closed build terminals through `launch.py resume <ticket>` (and `loop_record.py update <ticket> --terminal <address>` if already resumed by hand).
- **Tests**:
  - `skills/dispatch/scripts/test_loop_record.py`: TDD coverage for `--terminal` updates, repeated terminal replacements, label/cwd/state/chat/scratch validation, post-restart terminal precedence, and real `docket doc show loop` verification.
  - `skills/dispatch/scripts/test_launch.py`: TDD coverage for Pi resume from finished screen, agy resume with guard reinstall, session-store fallbacks (agy SQLite DB and Pi session dir), and refusals (live terminal, missing session ID, stop instruction).
  - `skills/dispatch/scripts/test_go_state.py`: coverage verifying `unreported()` follows the resumed `Terminal` (`live`/`working` not flagged; `idle` flagged) rather than `Previous terminal`. (`go-state.py` itself needed no edits, staying clear of `sk-h18`.)

## Evidence

- **TDD (RED -> GREEN)**:
  - `test_loop_record.py`: failed first on unrecognized `--terminal` and post-restart `t10 != t11`, then passed (19/19, including real `docket doc show loop`).
  - `test_launch.py -k test_resume`: failed first on invalid choice `'resume'`, then passed (6/6).
  - `test_go_state.py -k test_unreported_follows_resumed_terminal_not_previous`: passed (1/1).
- **Live scratch agy verification**:
  - Created scratch Git repo with local bare remote at `/tmp/sk82s-live.DnTmem/repo` and worktree `/tmp/sk82s-live.DnTmem/probe-build`, ticket `probe-7xw`.
  - Started scratch agy build `t2ps`, waited for turn 1 (`status=done`), killed `t2ps`, ran `launch.py resume probe-7xw` -> exited 0 and printed `t2pt`.
  - `hc wait t2pt --timeout 15 --json` returned `{"reason":"status","status":"idle","terminal":"t2pt","turn":0}`.
  - `hc get t2pt --json` confirmed `labels={"herdr.space":"probe-build","ticket":"probe-7xw",...}`, `die_with_parent=false`, `argv` with `--conversation 5536f1d4-4175-4b51-a2c5-b57dfffbd733 --dangerously-skip-permissions`.
  - `docket doc show loop probe-7xw --json` exited 0 with `"previous_terminal":"t2ps","terminal":"t2pt"`.
  - Verified `/tmp/sk82s-live.DnTmem/probe-build/.agents/hooks.json` was installed and `git status --porcelain` was clean.
- **Pi path**: Verified with fakes in `test_launch.py` (both `hc read` screen extraction and `~/.pi/agent/sessions/` fallback); not run live because Pi models are limited today.
- **Scratch terminals stopped with `hc kill`**: `t2pq`, `t2pr`, `t2ps`, `t2pt`.

## Review findings (against `80906cdb2ddfadc767c9d33bc2a0f21a68ee7d59`)

- **Standards**: 0 Critical, 0 Important, 0 Minor. Python 3.9+ compatible (verified via `uv run --python 3.9`), lock ordering matches `start`/`restart`, `scripts/check.py` passes with 0 errors.
- **Spec**: 0 Critical, 0 Important, 0 Minor. All requirements in `sk-82s` and the brief are covered; `restart`, `round`, and `go-state.py` `hold_state` are untouched.
- **Risk**: 0 Critical, 0 Important, 1 Minor (open, pre-existing behavior):
  - *Minor*: Re-resuming a build a second time while the first finished terminal still remains in `hc ls --all` under the same `name` hits `available()`'s `name in use` check until the earlier finished terminal is removed (same constraint as `restart`/`round`).
  - Persistence (`loop.md` single-field uniqueness) proven against the real `docket doc show loop` binary; agy guard safety proven by unit tests and live scratch check.

## Remaining work

- Live wording check sessions for the one-line additions in `skills/dispatch/recovery.md` and `skills/dispatch/launch.md` (held by owner until a Pi model resets).
- Optional live Pi resume check once Pi model quota resets (covered by fakes today).

## Commit

- `5bdbf15585c825b7ed970303654d128d2f0e41f5` (`sk-82s: add launch.py resume and loop_record --terminal`)

## Final gate output

Recorded at passing HEAD `5bdbf15585c825b7ed970303654d128d2f0e41f5`:

```bash
(cd "~/dev/utils/skills" && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-82s \
  --gate 'python3 scripts/check.py' \
  --gate 'nice -n 19 python3 -m unittest discover -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python -m unittest discover -s skills/dispatch/scripts')
```

Output:
```text
check_gate sk-82s: ok
gates feat/sk-82s-resume: ok
```
(Individual check before commit also confirmed `68 skills, always-on ~2469/2500 tokens, 0 errors` and `Ran 537 tests ... OK`.)
