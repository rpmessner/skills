# sk-4v2.1 report: build records use ~ from the start

Commit: `d192ac0c` on `fix/sk-4v2.1-tilde-records` (one commit on base `eb49bd1d`). Gate passes at that HEAD.

## What changed
- **Measured first.** In docket, 727 build files are modified, and the diffs are only `~` against the full home path. Skills shows the same shape on a smaller scale. Most of the remaining full paths in the skills records are in `Stage log` `evidence` and `reason` text, plus a few `Reviewed` lines from older writers.
- **Writers** (`loop_record.py`, `launch.py`)
  - `loop_record.scrub_home()` writes the home folder as `~` at path boundaries only. `/home/me-elsewhere` and `/home/mex` stay as they are.
  - Stage moves, checks and events call it through `_recorded()` for `reason`, `evidence` and the event details. `_note()` stays a pure validator, because the runner validators compare its output.
  - `launch.note()` calls it for every `- Key: value` line it appends. This is the writer that put the full brief path in `Step up recovery`.
  - Already shortened before this change: Worktree, Brief, Report, `Reviewed`, runner result paths and agent inputs, and the brief template paths.
- **Readers**
  - Already accepted both forms: `loop_record.read`, `reviewed`, `current_report`, `worktree_path`, go-state, instruct and the worktree_sweep brief rewrite.
  - One reader needed a fix. The step-up recovery guard in `launch.py` compared the raw stored line with the expanded Brief, so a `~` line would never match and a refused recovery could be retried. It now expands the stored value first.
- **Cleanup**: a standalone script, `skills/dispatch/scripts/tilde_records.py`, not a `closeout.py` subcommand. I chose a script because `closeout.py` already has open PRs 376/377 editing it, and this is a one-time job. It reuses `sync-main.py`'s `managed()` and `scrub()`, so "committed copy" means exactly what publish means.
  - Dry run by default, `--apply` writes, and `--repo` is repeatable.
  - It rewrites a tracked record under `tickets/ questions/ steps/ builds/ docs/specs` only when scrubbing the local copy gives exactly the committed bytes.
  - It lists every other changed record as untouched, with the reason. It skips files outside the managed folders (`gate-fail-*.log`, `evidence/`).
- **Docs**: one line each in `closeout.md` (step 10) and `recovery.md` naming the script.

## Evidence
- **Writer tests, red then green**
  - `test_loop_record`: `test_stage_log_records_the_home_folder_as_tilde` and `test_scrub_home_leaves_other_paths_alone`. Both failed before the change.
  - `test_launch`: `test_step_up_recovery_is_recorded_with_tilde_and_read_in_either_form` failed on the full path before the fix. `test_build_records_never_hold_the_full_home_folder` walks every file in `builds/demo-1` after a fake-`HOME` prepare, start and a failed restart. It passed from the start, because the templated brief and Worktree/Brief/Report fields were already shortened; it guards them against regressing.
- **Reader tests**
  - `test_readers_accept_the_home_folder_as_tilde_or_in_full` covers `read`, `current_report`, `reviewed` and `worktree_path` in both forms.
  - The step-up test covers both forms on the recovery guard, including a record on disk with the full path.
  - go-state and instruct already have `~` tests.
- **Cleanup tests**: `test_tilde_records.py` runs a dry run (no writes, counts and lists correct) and `--apply`. Apply rewrites only the home-only file. It leaves a file that also has another change, a file with no home folder, a `gate-fail` log and a file outside the records folders untouched, and a second run reports `rewrite: 0`.
- **Cleanup dry-run counts (read-only, nothing applied)**
  - skills (`~/dev/utils/skills`): rewrite 0, untouched 26. The 26 have other changes, such as uncommitted stage-log lines.
  - docket (`~/dev/utils/docket`): rewrite 715, untouched 26, all "differs beyond the home folder".
- **Gate**
  - Command, run from the main checkout: `closeout.py gate sk-4v2.1 --gate-timeout 5400` with the 8 gates from the brief, in order. `gates fix/sk-4v2.1-tilde-records: ok`, exit 0.
  - The gates ran with the other sessions' gates on the machine, and took about an hour.
  - Passing HEAD: `d192ac0cb76631722dee2b45f9916dcea4de663d`.
  - Gate terminal: t839, already exited. It is labelled `ticket=sk-4v2.1 scratch=1`, name `sk-4v2.1-gate`, for retire to remove.

## Review notes (self-review in this session, no subagents)
- **Standards:** the change is small and uses the existing `home_relative` and `sync-main` conventions. The scripts stay compatible with Python 3.9, which gates 7 and 8 confirm. I added no abstraction beyond one `scrub_home` function.
- **Spec:**
  - Writers, readers and cleanup behave as the three checklist items in sk-4v2.1 require.
  - A gap: stage-log evidence passed in by a coordinator that is not under `HOME` is not rewritten. That is intended.
  - A gap: `gate-fail-N.log` and `evidence/` files can still hold full paths. `sync-main` does not manage them, so they never reach a committed copy and don't produce the modified-file noise.
- **Risk:**
  - Persistence: the `reason` and `evidence` values stored in the log change only where they contained the home folder. No reader compares the stored `evidence` with a path. Readers of `evidence` match `branch HEAD <sha>` and `<pull> at <head>` only, and I checked both.
  - Wire format: `docket` reads the stage log as opaque strings.
  - Concurrency: the new code adds no locking, and the writes stay inside the existing locked appends.
  - Unverified: the cleanup against the real checkouts with `--apply`, which the brief rules out. Its dry-run counts are the evidence.
- **Merge:** sibling work edits `launch.py` (sk-0kq.12, in `launch_worker`) and `worktree_sweep.py` (sk-gmv.4). My `launch.py` edits are in `note()` and `stopped_step_up_grant()`, and I did not touch `worktree_sweep.py`.

## Remaining
- Coordinator runs `tilde_records.py --apply` on docket and any other checkout once this merges. This covers the old records with full paths.
- Old committed records that still hold the full path in git history are unchanged, as agreed.

## Try it
Not user-facing (no browser or preview). To see the cleanup: `python3 ~/dev/utils/skills-worktrees/sk-4v2.1-tilde-records/skills/dispatch/scripts/tilde_records.py --repo ~/dev/utils/docket` should report `rewrite: 715, untouched: 26` and change nothing.
