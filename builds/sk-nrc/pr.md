## Summary

Finished builds no longer fill `/tmp`, and the coordinator hears about a filling `/tmp` while commands still work. On 2026-12-24, at about 2:35–2:55 PM, every coordinator and build stopped with "Disk quota exceeded". Four leftover cargo `target` folders in Claude Code scratchpads held 20 GB of the 25 GB limit, and the shell guard then refused every command, cleanup included.

```diff
 closeout.py retire
+  remove_scratch_caches: in the retired build's own Claude scratchpad (from its transcript's structured
+  attachment.snapshot.scratchpadDirectory), remove folders with a valid CACHEDIR.TAG; keep any a live process holds
 closeout.py check_publish
+  an unsafe path under an untracked .pi/<ticket>/<copy> names that folder: remove it, rebuild "before" outside the worktree
 go-state.py
+  tmp_pressure wake item at >= 70% of /tmp: names the largest cache-like folders; read only
 builder worker, brief template, closeout.md, go-queue.md, dispatch SKILL
+  a second copy (e.g. for before pictures) is built from a git worktree or archive under /var/tmp, never in the worktree
```

Tickets: sk-nrc

## Evidence

- **Tests:**
  - retire removes only its own session's tagged caches, and keeps a held cache;
  - a quoted foreign scratchpad path is never used (round 2, after review);
  - held paths count through `cwd`, `exe` and `maps` (fake `/proc`);
  - the unsafe `.pi` copy is named;
  - `TmpPressureTest` (3 tests).
- **Layout probe:** a session's scratchpad is `/tmp/claude-<uid>/s/<N>/scratchpad`, linked only in that session's transcript.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.
- **Left as is:**
  - caches already left behind before this change;
  - the shell guard needing a temp file, which belongs to dotfiles.

## Merge Danger

**Door:** one-way for the deleted cache folders, which are regenerable build output. Otherwise two-way.

**Blast Radius:**
- Retire in every dispatch repo deletes `CACHEDIR.TAG` folders inside the retired build's own scratchpad.
- go-state adds a read-only wake item.
- Publish adds one more refusal hint.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
