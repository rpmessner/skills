## Summary

Build records now write `~` for the home folder from the start, so a record you haven't touched stops showing as modified after publish. Publish already shortened home to `~` in the committed copy but left the full path locally. On 2026-12-25 that accounted for 715 of the docket checkout's 727 modified build files.

```diff
 loop_record.py
+  scrub_home(): home → ~ at path boundaries; applied to stage, check and event reason/evidence
 launch.py
+  note() scrubs every line it appends
   step-up recovery guard: expands the stored Brief before comparing (bug: a ~ record never matched)
+tilde_records.py (one-time cleanup; dry run by default, --apply writes)
+  rewrites a record only when its home folder is the sole difference from the committed copy
```

Tickets: sk-4v2.1

## Evidence

- **Red, then green:** the writer tests and the step-up guard test failed before the change. A walk of every file in a fake-`HOME` build's records finds no full home path.
- **Readers:** `read`, `current_report`, `reviewed` and `worktree_path` accept both forms.
- **Cleanup dry runs, nothing applied:** docket rewrite 715, untouched 26; skills rewrite 0, untouched 26 (other changes). It uses publish's own `scrub`.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way for the writers. `--apply` rewrites local files, but only to bytes already committed.

**Blast Radius:**
- New records in every dispatch repo store `~`.
- The coordinator runs the cleanup on each checkout after merge.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
