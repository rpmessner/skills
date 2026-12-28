## Summary

Close-out writes a `check-start` row to the build's stage log just before each gate receipt run, so docket can show "Tests running" and since when until the result row arrives (sk-xr6.117, docket `docs/specs/home.md` decision 35; docket reads it in docket-boo.11).

```
loop.md Stage log
+ {"kind": "event", "event": "check-start", "check": "gate", "head": <sha>,
   "stage": ..., "foreman": ..., "evidence": "gates started for <branch> by <terminal>"}
  {"kind": "check", "check": "gate", "head": <same sha>, "result": "pass"|"fail", ...}   (unchanged)
closeout.py   gate_start() in run_gates for receipt runs (gate, publish, regate); same head as the result
loop_record.py  check-start in EVENT_DETAILS (check='gate', 40-hex head, evidence required)
factory.yaml  x-house.stageEvents += check-start
```

## Evidence

- Tests:
  - the start is written before the gate command runs;
  - start and result heads match on gate, publish and regate (publish and regate use the merge commit);
  - a killed pass leaves a start with no result, and the next pass starts and finishes normally;
  - stage-log readers and the verifier ignore the row;
  - the evidence holds no path.
- Docket's coordinator accepted the shape and the head-matching rule (docket-boo.11).
- A logged run with no `HC_TERMINAL_ID` now refuses before the gates instead of after them.
- All eight repo gates pass at 5cc34e91 (`builds/sk-xr6.117/gates.json`).

## Merge Danger

**Door:** two-way; one new event row.

**Blast Radius:** every gate receipt run in every repo writes one more stage-log row. Foreman's replay passes over unknown events; `factory.yaml`'s `stageEvents` change rides foreman's single runner update after the sk-04s work.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
