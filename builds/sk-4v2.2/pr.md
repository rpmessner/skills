## Summary

Check results and failed-check logs stay on the machine that made them, and are cleared 14 days after their ticket closes and its pull requests merge. Tickets, specs, briefs, reports and stage logs are still committed. On 2026-12-25 docket's checkout listed 532 of these files as untracked.

```diff
 sync-main.py
+  after a real sync: info/exclude += builds/*/gates.json, builds/*/gate-fail-*.log   (every dispatch checkout)
+  then clear_checks(apply): closed ticket + all its PRs merged + 14 days, never tracked files
+  gates.json is unmanaged in records PRs, like gate-fail-*.log
+ clear_checks.py  (dry run by hand; --apply)
 .gitignore      the same two patterns for skills
 closeout.md     step 11
```

Tickets: sk-4v2.2

## Evidence

- **Tests:** after a sync, `git status` no longer lists the files. A sync clears an old file of a finished ticket and keeps a fresh one. A failed lookup keeps the file and the sync still succeeds. Open tickets, unmerged PRs, tracked files and symlinks are never cleared. 39 tests OK across `test_sync_main` and `test_clear_checks`.
- **Readers checked first:** close-out reads the gate record from disk, so a PR still shows its checks as passed.
- **Dry runs today:** 0 files would clear in skills (331 on disk) and in docket (674), since none is 14 days old yet.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** one-way for cleared files. They're local and can't be recovered, but each ticket is closed, its PRs merged, and 14 days have passed.

**Blast Radius:**
- Every dispatch checkout's `info/exclude` and old check files.
- Files already in history stay.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
