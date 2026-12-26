# Review: sk-xr6.111 at 65fb7af

## Spec
- **Cause:** the hang test ran `coordinator-start` with its own 9-second alarm under a 10-second harness timeout. Measured runs took 9.04 to 9.08 s at load 12 to 18, so a spike past about 1 s of margin failed PR 382's regate on 2026-12-25.
- **Fix:**
  - `coordinator-start` reads `COORDINATOR_START_ISSUE_DEADLINE`, defaulting to 9, so production is unchanged;
  - the hang tests set 5 s;
  - the harness timeout becomes a 60-second backstop that fires only if the script ignores its deadline.

  The normal path takes 0.14 s under load.
- **Evidence:**
  - three loaded passes, all 83 tests OK, at load 17 to 20;
  - each hang test ends at its 5-second deadline;
  - a mutant with the alarm removed fails both hang tests.
- The failure wasn't reproduced before the fix. The measured 1-second margin, plus PR 382's real failure, stand in for it.

## Standards and risk
- A test-only environment hook, as the brief allowed. Production keeps 9 s.

Result: pass.
