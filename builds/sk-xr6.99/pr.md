## Summary

The factory stage-log check no longer leaves `FactoryTables.tla` modified. A killed `mutants.py` run used to leave a mutant's broken table in the tracked file, because the real table was restored only in a `finally` block that a kill skips. Today that showed up as a dirty tree after sk-78y's gates.

```diff
 verify-factory-stage-log
-  mutants.py: write each mutant's table into the tracked FactoryTables.tla; restore it in `finally`
+  mutants.py and check.py collect(): render each table into the TLC temp folder for that run
+  check.py main(): write the committed file from the unmutated render, first
+  test_generated.py: a mutant run, or a killed one, leaves the committed table byte-identical
```

Tickets: sk-xr6.99

## Evidence

- **Repro on the old code:** `kill -9` during `mutants.py` left `FactoryTables.tla` modified. Dropping the `startup fallback`/`prepare` row and exiting without `finally` removes exactly the row sk-78y saw.
- **Red, then green:** `test_mutant_run_leaves_the_committed_table_alone`.
- **After the fix, in a fresh clone,** the tree stays clean after each of:
  - `check.py` twice;
  - `mutants.py`;
  - `check.py` after mutants;
  - a `kill -9` mid-mutants.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the new `test_generated.py`, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:** the verify-factory-stage-log skill's check and mutants. The committed table is unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
