# Report r2: sk-nrc (leftover compile caches fill /tmp)

Worktree: ~/dev/utils/skills-worktrees/sk-nrc-tmp-caches on fix/sk-nrc-tmp-caches. Base ff0b5170. Passing HEAD 63bc353f5bb89b12deda9116ed46e8b141e57d65.

## This round

Coordinator review findings from r1 (brief-r2.md):

1. **Important, fixed: retire could delete another session's caches.** `session_scratchpads` regex-scanned whole transcripts, so quoted text named foreign scratchpads. It now parses each JSONL line, skips unparseable lines, and takes only `attachment.snapshot.scratchpadDirectory` from records whose `sessionId` (when present) is the retired session. The `CLAUDE_SCRATCHPAD` fullmatch is kept. I checked the real field on this session's transcript: 8 structured records, all with that session's id.
2. **Minor, fixed: wake item named.** `skills/dispatch/SKILL.md` wake-up list now includes `tmp_pressure`, pointing to `go-queue.md`.
3. **Minor, fixed: held-path branch tested.** `open_paths` takes a `proc_root` parameter (default `/proc`). New test builds a fake proc tree and checks that `exe`, `maps` and `cwd` paths count, and that a process with no readable fds and a non-numeric entry are skipped without error. No refactor beyond the parameter.

## Commits (r2)

- `f57ee9da` fix(sk-nrc): read scratchpads from structured transcript fields only
- `63bc353f` docs(sk-nrc): name tmp_pressure in dispatch wake-up list

Round 1 commits remain: `b7dd2c19`, `18ed2613`, `40feface`.

## Evidence

- Focused tests pass (8): `test_retire_removes_only_its_sessions_tagged_caches`, `test_quoted_scratchpad_text_never_names_another_session` (new), `test_open_paths_counts_executables_and_mapped_files` (new), `test_unsafe_pi_copy_names_the_untracked_copy`, `test_retire`, and `test_go_state.TmpPressureTest` (3).
- `scripts/check.py`: 0 errors.
- Final gate: `closeout.py gate sk-nrc --gate-timeout 5400` with `TMPDIR=/var/tmp`, terminal t7y6. Record in `builds/sk-nrc/gates.json`, tip 63bc353f, all 8 exit 0:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

## Review notes (r2, Standards / Spec / Risk)

- **Standards**: no findings.
- **Spec**: r2 items 1 to 3 done. The "never another session's scratch" test now includes quoted-path decoys: a tool-result message quoting a foreign path, a plain-text mention, and a foreign session's structured record.
- **Risk**: the new parser skips malformed lines and records from other sessions. Open, minor: the quoted-text test checks the plain-text decoy, which the old regex matched. The escaped-in-JSON decoy would not have matched the old regex, so it is not a regression test by itself.

## Remaining / follow-ups

- Unchanged from r1: the 70% threshold is filesystem usage, not the user quota; `/tmp` is walked on every go-state call while above threshold; earlier session ids from relaunched builds are not cleaned; existing leftover caches are not removed by this change.
- Dotfiles coordinator: the shell guard's temp-file need is out of scope.

## Try it

No user-facing change. No preview, walkthrough or browser check.
