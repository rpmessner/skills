## Summary

The dispatch tests that failed only when the machine was busy now pass under heavy load, so a gate no longer fails and costs a 20 to 60-minute rerun of the serial merge queue (sk-xr6.118).

```
test_closeout.py  process-group fixtures write child.pid before signalling acquisition (race removed)
                  test harness deadlines 5–20 s → TEST_TIMEOUT = 120 s; behaviour timeouts still asserted
                  gate-timeout cases use GATE_TEST_TIMEOUT = 10 s instead of 0.8 s
test_launch.py, test_instruct.py  one harness deadline each → 120 s
```

## Evidence

- On 2026-12-26 at load average 30 to 58, gates failed and then passed on rerun. Affected: PR 386's regate (twice: `child.pid` missing, then a capture-after-acquisition timeout), sk-04s.11, sk-04s.12, sk-xr6.115 and this build's own first gate (`test_instruct`).
- Under pinned CPU load (`builds/sk-xr6.118/evidence/`), 5 of 11 tests failed before the change and all passed after. The focused flaky tests passed 10/10.
- No test skipped or deleted.
- All eight repo gates pass at 0b7a934e (`builds/sk-xr6.118/gates.json`).

## Merge Danger

**Door:** two-way; tests only.

**Blast Radius:** the dispatch test suite. It's slightly slower (several gate-timeout cases wait about 12 s), and a real hang now takes up to 120 s to report instead of 10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
