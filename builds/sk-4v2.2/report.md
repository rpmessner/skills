# sk-4v2.2 report: check results and failure logs stay out of git

Branch `fix/sk-4v2.2-check-logs`, commit `5a66a56c` (one commit on base `ff944265`). Complete.

## What changed
- `.gitignore`: `builds/*/gates.json` and `builds/*/gate-fail-*.log`.
- `sync-main.py` `managed()`: `gates.json` joins `gate-fail-*.log` as unmanaged, so records PRs never publish them. Two-line change, to keep the conflict with PR 384 (sk-4v2.3, same function) small.
- New `skills/dispatch/scripts/clear_checks.py` (+ `test_clear_checks.py`, 12 tests). Dry run by default, `--apply` deletes. It clears a ticket's check files only when the ticket is closed, every PR for it (head branch contains the exact ticket id) is MERGED, close and merge are each at least 14 days ago, and the file's own mtime is at least 14 days old. Files tracked in history, symlinks and open tickets are never touched. `KEEP_DAYS = 14` is a constant: docket's project settings expose no cleanup time yet.
- `closeout.md` step 11 documents it.
- Deviation: the brief says "a clearing step in an existing script". I added a small new script, as sk-4v2.1 did with `tilde_records.py`, because `closeout.py` and `sync-main.py` are being edited by sibling PRs. It is not called from `retire`; it is run by hand (or a later ticket can wire it in).

## Readers (checklist item 1)
- `gates.json`, all read from disk: `closeout.py` `gate_record` (:1659) and callers at :904, :1260, :1337, :2774, :2928, :2942; written/removed at :955, :1393. The tip-merge trial writes `tree.parent/'gates.json'` (:2906). `build_records` (:1152) already never commits it. `sync-main.py` `fresh_receipt` reads it from disk.
- `gate-fail-*.log`: written by `closeout.py` `gate_log` (:1204); `sync-main.py` already treated it as unmanaged.
- Docs and notes only (reviewer inputs, research notes): `docs/specs/factory-runner*.md`, `notes/2026-12-19-*`.
- Docket (read only): `crates/docket-core/src/pull/merge_types/gate_carry.rs:40-49` (`publish_document`) classifies `builds/<t>/<file>` as a publishable document unless it is `evidence`, `loop.md` or `gate-fail-*.log`, so it would still treat `gates.json` as publishable. No docket code reads either file from git. It is harmless today because the file is ignored and never in a diff. For consistency docket should add `gates.json` to that exclusion. Not done (off limits).
- Stage logs (`loop.md`): not touched; they stay in git.

## Evidence
- Red: `test_clear_checks` failed on import before `clear_checks.py` existed. After the changes, 12 tests pass: managed/ignore (`git check-ignore` on the repo's own `.gitignore`), clears closed+merged+old, dry run, open ticket never cleared, unmerged/missing/mixed PRs kept, 13-day boundary, fresh file kept, tracked history kept, unknown ticket kept, exact ticket-id match, symlink not followed.
- Gate: `closeout.py gate sk-4v2.2 --gate-timeout 5400` with the eight commands from the brief, run in Herdr terminal t86p from the main checkout, exit 0, `check_gate sk-4v2.2: ok`, `gates fix/sk-4v2.2-check-logs: ok`. Recorded at HEAD `5a66a56c`, in `~/dev/utils/skills/builds/sk-4v2.2/gates.json`. Earlier ad hoc dispatch run: 1322 tests OK.
- Not exercised end to end: `--apply` against real docket/gh. The tests inject ticket and PR data.

## Review
- Standards: scripts follow the sibling pattern; no abstraction beyond one module; docs terse.
- Spec: all four checklist items met. Clearing waits for close and merge and 14 days; "PR still shows checks passed" holds because the gate record is read from disk and the ignore doesn't affect that.
- Risk (persistence): a closed ticket with no PR is never cleared (conservative; stays on disk). Matching PRs by head-branch name containing the ticket id could miss a differently named branch; that fails safe (kept).
- Open: the 105 gate files already in history stay. If clearing runs on a machine where a file is tracked it is skipped.

## Discovered work (for the coordinator)
- Docket: add `gates.json` to the `publish_document` exclusion in `gate_carry.rs`.
- Optionally wire `clear_checks.py --apply` into `retire` or a periodic job; read the cleanup time from docket settings when it exists.

Test sessions: none. Terminal t86p (gate) has ended.
