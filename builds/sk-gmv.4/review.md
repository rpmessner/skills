# Review: sk-gmv.4 at a14e096

## Standards
- Deletions: 37 lines in, 457 out. No unused imports, still Python 3.9.

## Spec
- **Deleted:** `--move` and the move machinery (`move_tree`, the pi, brief and dependent rewrites, `MigrationRefused`), plus helpers only the move used: `write_record`, `private_file`, `record_checkouts`, `destination`, `Loop.checkout`, and the `legacy`/`migrate` parameters.
- **Added:** the rule `unmerged → keep`, needed so a published, idle, unmerged worktree with no loop still matches a rule. A test covers it.
- `recovery.md` keeps the note that `Moved from` is still read in old records. The removal path is unchanged.
- No callers remain in skills, dotfiles, docket, form-engine or foreman. The read-only dry run on skills shows `remove=0 keep=11`.

## Gate 5
- Gate 5 failed: 86 `test_closeout` failures ("pi --list-models … exit status 1"), the same on the base `afbb56e`. That's the `XDG_STATE_HOME` leak, which PR 378 (sk-xr6.103) fixed on main after this branch's base. Publish merges main and runs every gate, so the fix is in that run.

## Risk
- `--move` now exits 2. It was a one-time migration that the owner chose to delete (sk-q-748f470ce107e11b, "Delete it anyway").

Result: pass.
