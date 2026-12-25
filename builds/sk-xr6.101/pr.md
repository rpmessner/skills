## Summary

`closeout.py regate` now takes `--gate-timeout` and `--admission-timeout`, like `gate` and `publish`. On 2026-12-24, PR 359's regate failed when the merge-approval check passed the fixed 30-minute limit while another publish loaded the machine. The same gates had passed twice in the publish under `--gate-timeout 5400`.

```diff
 closeout.py parser
-  for runner in (gate, publish): --gate-timeout, --admission-timeout
+  for runner in (gate, publish, regate): --gate-timeout, --admission-timeout   (same positive-seconds check)
 closeout.md, solo builds
+  pass the publish's --gate-timeout to regate when the machine is busy
```

Tickets: sk-xr6.101

## Evidence

- **Red, then green:** `test_regate_takes_the_gate_timeout` failed first with "unrecognized arguments: --gate-timeout 0.8". It now times out at 0.8 seconds.
- **Regression:** the existing regate tests pass (approval kept, merge subject, legacy).
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:** an optional flag on `regate`; the default is unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
