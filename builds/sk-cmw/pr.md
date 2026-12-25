## Summary

A pull request that changes a project's branch settings (`docket.toml`) or its after-merge install command (`.agents/closeout.toml`) now always needs your Approve, even in Personal and Prototyping projects. Docket's merge-route research (docket-d6j.1, 2026-12-24) found the gap. In a no-Approve type, a PR could drop `release_branches`, or add an install command that `closeout.py install` runs with `sh` after the merge. Today only form-engine is on such a type.

```diff
 factory/factory.yaml  x-house.merge-types.protectedPaths
   - agents/claude-hooks/
   - pi/house-guard/
   - factory/
   - .factory/
+  - docket.toml
+  - .agents/closeout.toml
 scripts/check_factory.py
+  REQUIRED_PROTECTED_PATHS includes both, so a later edit can't drop them
 docs/specs/merge-types.md decision 6
+  lists the two new defaults
```

Tickets: sk-cmw

## Evidence

- **Red, then green:** three failures before the fix, including the real `factory.yaml` lacking `docket.toml`. 42 tests pass after.
- **How docket reads it:** `FactoryPolicy::load` in docket's `crates/docket-core/src/pull/merge_types.rs` reads this list from skills' `factory.yaml`. A no-Approve type touching a listed path then needs your Approve.
- **Not yet tried live:** `docket pull show` on a prototyping project.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- More PRs need Approve in Personal and Prototyping projects; nothing becomes looser.
- Editing `factory.yaml` pauses foreman's runner until its pin updates; the coordinator tells foreman at merge.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
