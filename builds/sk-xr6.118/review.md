# Review: sk-xr6.118 at 0b7a934e

## Spec
- Tests only, and none skipped or deleted. Harness deadlines (how long the test waits for a CLI) rise to 120 s, kept apart from the behaviour under test. The process-group fixtures publish the child PID before signalling acquisition, so the race behind the missing `child.pid` is gone. The flakes were reproduced under pinned CPU load (5 of 11 failed before, all passed after, plus 10/10 focused). The extra `test_instruct` flake found by the gate is covered too. All load processes were stopped by PID.

## Standards
- Assertions keep their meaning and gain messages. Behaviour timeouts (gate, admission, lock) are still asserted.
- Minor: some gate-timeout tests now wait about 12 s instead of about 1 s (`GATE_TEST_TIMEOUT = 10`). That makes the suite slightly slower, but far cheaper than 30-minute reruns.

## Risk
- Test-owned fixtures only. All eight gates pass at 0b7a934e.

Verdict: pass.
