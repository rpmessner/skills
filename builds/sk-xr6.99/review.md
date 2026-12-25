# Review: sk-xr6.99 at bab2146

## Standards
- Small changes to `check.py` and `mutants.py`, and a new `test_generated.py` beside them. `SKILL.md` notes where tables are rendered.

## Spec
- **Cause found, with evidence:** `mutants.py` wrote each mutant's table into the tracked `FactoryTables.tla` and restored it only in `finally`. A killed run (SIGKILL, or SIGTERM without a handler) leaves the mutant's table. Dropping the `startup fallback`/`prepare` row and exiting without `finally` reproduces sk-78y's diff exactly. Today's gate kills (timeouts, the full-disk stop) fit.
- `check.py`'s own render is deterministic (sorted rows and edges, one literal `FACTORY_STEPS`).
- **Fix:** mutants render into each TLC temp folder, and `main()` writes the committed file only from the unmutated render. In a fresh clone, two `check.py` runs, a `mutants.py` run, `check.py` after mutants, and a `kill -9` mid-mutants all leave the tree clean.
- Keeping the committed file is reasonable: the statechart reading step in `SKILL.md` reads it.

## Risk
- Only the verify skill changes. The new test isn't under an existing gate, so publish adds `test_generated.py` as a gate.

Result: pass.
