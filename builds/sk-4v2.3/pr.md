## Summary

New pictures in build folders stop being committed with build records. PR pictures still go to the `pr-assets` branch and are linked from the PR. The records step treated only `builds/<t>/evidence/` as off-limits, so docket's pictures in `design/`, `captures/`, `shots/` and similar rode every records PR: 569 PNGs, about 113 MB of a 125 MB repo.

```diff
 sync-main.py  managed()
+  .png .jpg .jpeg .gif .webp anywhere under builds/ are not records
 .gitignore
+  builds/**/*.{png,jpg,jpeg,gif,webp}
 closeout.md
+  "Where pictures live": PR pictures → pr-assets via the manifest; private ones stay out of it
```

Tickets: sk-4v2.3

## Evidence

- **Red, then green:** four tests failed before the fix: pictures in any build folder aren't managed, publish never stages them, a published picture gets a `pr-assets` URL and no commit, and records skip `after/shot.png` and `shot.JPG`.
- **Measured:** skills tracks 3 PNGs (1.5 MB) and docket 569 (113 MB). History isn't rewritten.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- In a linked project like docket, a new design picture under `builds/<t>/design/` shows from disk on the machine that made it, but no longer reaches another machine through git.
- PR pictures are unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
