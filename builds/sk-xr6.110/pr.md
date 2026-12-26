## Summary

A full skills test pass now takes about 40% less time, so approved changes merge sooner. The test runner splits its two largest files into parts that run side by side, and the same tests still run on both Python versions. On 2026-12-25, seven finished changes queued behind one 23-to-28-minute pass at a time, while the largest test file ran alone at the end of each pass.

```diff
 run_tests.py
+  a module with > 150 tests (counted from source) runs as ceil(n/100) parts, every Nth test,
+  each part its own process with its own timeout; failures name "module part i/N" and the test
+  summary: "Ran N tests in Ts across M modules in P processes, J jobs"
 AGENTS.md  one sentence on splitting
```

Tickets: sk-xr6.110

## Evidence

- **Same tests:** 1294 + 67 before and 1299 + 67 after on both Pythons; the +5 are the new runner tests. Split runs report the same total.
- **Faster:** a full dispatch pass drops from 656 s to 388 s under load 10 to 17.
- **Steady:** three passes in a row beside a looping dotfiles suite took 373 s, 373 s and 401 s, all green.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Every skills test run, in builds and gates.
- The job count stays at a quarter of the cores, so load doesn't rise.
- A module-level setup runs once per part.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
