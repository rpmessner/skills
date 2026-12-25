# Report: sk-nrc (leftover compile caches fill /tmp)

Worktree: ~/dev/utils/skills-worktrees/sk-nrc-tmp-caches on fix/sk-nrc-tmp-caches. Base ff0b5170. Passing HEAD 40fefacec4167a5683903eac6f218fa30fb464ec.

## What changed

Commits:
- `b7dd2c19` fix(sk-nrc): retire removes a build's own Claude compile caches
- `18ed2613` feat(sk-nrc): wake the coordinator when /tmp nears its size
- `40feface` docs(sk-nrc): second copies go outside the worktree; name the tmp wake item

1. **Retire cleanup** (`skills/dispatch/scripts/closeout.py`). `check_retire` reads the build terminal's argv for its Claude session id (`LAUNCH['claude_session_id']`). The new effect `remove_scratch_caches` runs after `remove_terminals`. It takes the session's scratchpad paths from `~/.claude/projects/*/<session>.jsonl` (`"scratchpadDirectory"`), which the probe confirmed is written there. It removes directories with a valid `CACHEDIR.TAG` inside that scratchpad. It skips any directory a live process holds (cwd, exe, fds, maps). Pictures, logs, notes and other sessions' scratch are untouched.
2. **Unsafe-path hint** (coordinator scope change). `safe_path` now names the untracked `.pi/<ticket>/<copy>` folder when an unsafe path sits under it, and says to rebuild the "before" copy outside the worktree.
3. **Near-quota wake item** (`skills/dispatch/scripts/go-state.py`). `tmp_pressure` appears in go-state output when `/tmp` is at 70% or more of its size. It names up to five of the largest cache-like folders and sets `board: work`. It only reads.
4. **Guidance**: standing rule in `factory/workers/builder/worker.md`; fixed line in `skills/dispatch/brief-template.md`; lines in `skills/dispatch/closeout.md` (retire) and `skills/dispatch/go-queue.md` (wake-up).

Layout probe (probed from the live session, not assumed): the per-session scratchpad is `/tmp/claude-1000/s/<N>/scratchpad`, where `<N>` is not derivable from the session id. The mapping is only in the session transcript. The per-session folder `/tmp/claude-1000/<slug>/<session-id>/` holds `tasks/` and `started`, not the scratchpad link.

## Evidence

- New tests pass: `test_closeout.CloseoutTest.test_retire_removes_only_its_sessions_tagged_caches`, `test_closeout.CloseoutTest.test_unsafe_pi_copy_names_the_untracked_copy`, `test_go_state.TmpPressureTest` (3 tests). The retire test covers: tagged cache removed; held cache kept with a `keeping … a running process holds it` line; untagged `bogus` and `notes` kept; another session's scratch kept.
- Final gate: `closeout.py gate sk-nrc` in terminal t7xq, `TMPDIR=/var/tmp`, `--gate-timeout 5400`. Record in `builds/sk-nrc/gates.json`, all exit 0:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

## Review notes (code-review: Standards, Spec, Risk)

- **Standards**: no findings. Code follows the module's existing `require`/`git` helpers and effect-list wiring.
- **Spec**: all brief items met. Retire removes only tagged caches in the build's own scratch; held caches kept; other sessions never touched; warning fires and names largest folders; guidance names the second-copy location. Coordinator's scope change (safe_path hint and test) is done.
- **Risk**:
  - Fixed: the live-process check first looked only at cwd and fds. A running binary inside a cache is held through `exe` and mapped files, so I added both.
  - Open, minor: the 70% threshold uses filesystem usage, not the user quota that produced EDQUOT (80% of the tmpfs).
  - Open, minor: while above threshold, go-state walks `/tmp` on every call.
  - Open, minor: a relaunched build's earlier session ids are not in the terminal argv, so their scratch is not cleaned. The warning will still name it.
  - Open: the exe/maps branch has no direct test; only the cwd case is tested.

## Remaining work / follow-ups

- Dotfiles coordinator: the shell guard writes a temp file before every command, so a full `/tmp` blocks cleanup. Out of scope here.
- `skills/dispatch/SKILL.md` wake-up list does not yet name `tmp_pressure`; that file is outside the brief's allowed list.
- Existing leftover caches (for example under `/tmp/claude-1000/s/*/scratchpad/target`) are not removed by this change; only future retires clean their own build's caches.

## Try it

No user-facing change. No preview, walkthrough or browser check.
