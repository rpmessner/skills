## Summary

A change to the code that decides approvals now always waits for your Approve, whatever a project's type or settings say. Project settings will let a project loosen its merge rules (docket-n0r). Without this, an agent could change the approval code in a loosened project without you. It's the follow-on sk-cmw left open, now part of the project-settings work (decision 44).

```diff
 factory/factory.yaml  x-house.merge-types.protectedPaths
+  - crates/docket-core/src/pull/
+  - crates/docket-core/src/pull.rs
+  - skills/dispatch/scripts/closeout.py
+  - skills/dispatch/scripts/loop_record.py
+  - agents/claude-hooks.json
 scripts/check_factory.py   REQUIRED_PROTECTED_PATHS lists them too
 docs/specs/merge-types.md  decision 6 lists them
```

Tickets: sk-04s.1

## Evidence

- **Red, then green:** with the required list extended, the real `factory.yaml` failed with five "must include" errors. 68 tests pass after the edit.
- **Renames:** docket checks both names. `check_changes` in `merge_types.rs` matches `filename` and `previous_filename`.
- **Verdicts unchanged:** PRs 371 and 377 still read `owner_approved`. Skills is production, so a longer list changes nothing here.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- In Personal and Prototyping projects, PRs touching these files now need your Approve.
- Changing `factory.yaml` pauses foreman's runner until its pin updates.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
