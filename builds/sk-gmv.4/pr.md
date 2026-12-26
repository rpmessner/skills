## Summary

The worktree sweep no longer has the one-time `--move` migration. It keeps only the cleanup of merged, idle worktrees. The dispatch audit you accepted flagged the move as finished work kept alive. You chose to delete it even with about 130 sibling worktrees left unmoved (sk-q-748f470ce107e11b, 2026-12-25).

```diff
 worktree_sweep.py
-  --move, move_tree, pi/brief/dependent rewrites, FileRewrite, MigrationRefused, write_file,
-  write_record, private_file, record_checkouts, destination, legacy/migrate rules
+  rule: unmerged → keep ("not merged into the remote base")
   merged-worktree removal: unchanged
 recovery.md
-  the move paragraphs (Moved from is still read in old records)
```

Tickets: sk-gmv.4

## Evidence

- No callers of the deleted names remain in skills, dotfiles, docket, form-engine or foreman.
- **Dry run on skills:** `remove=0 keep=11`. `test_worktree_sweep`: 11 tests pass, including the new unmerged-keep test.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** one-way for the old sibling worktrees: moving them later means doing it by hand or restoring this code from history.

**Blast Radius:** `worktree_sweep.py --move` exits 2. Nothing else calls it.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
