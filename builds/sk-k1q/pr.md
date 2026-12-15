## Summary

First part of sk-k1q: the board check now agrees with docket on which holds are stale and which epics are finished, and the three scripts read a build record through one parser. Replacing these rules with docket's new queries (epic docket-hp7) is a later round; the ticket stays open for it.

```diff
 go-state.py stale_holds
-  any hold with no live wait, once it is over an hour old
+  a hold whose ticket target is confirmed closed: at once
+  a rescope hold: after an hour (the only one with a grace period, as in docket)
+  a hold on a ticket that cannot be found: still waiting, not stale (as in docket)
   duplicate asks, and an owner hold beside a pull request in review: at once, as before

 go-state.py finished_epics
-  every direct child closed
+  no open ticket anywhere beneath it

 loop.md
-  three copies of the field regex, two different
+  loop_record.fields(), one regex, used by launch.py, closeout.py and go-state.py
```

The stricter of the two old regexes was kept (field names are words and spaces); no record written by the launcher uses anything else.

## Evidence

- **Before:** tests showed no stale hold for a dependency closed five minutes ago, a stale hold for a two-hour-old wait on a ticket that could not be found, and an epic reported finished with an open grandchild.
  **After:** all three pass. The docket source lines the rules were read from are quoted in the build's report.
- The isolated-start test lists the new module's importers and passes.
- `nice -n 19 python3 -m unittest discover -s skills/dispatch/scripts` → OK (rerun at publish) and 268 tests OK under Python 3.9 (build's run); `scripts/check.py` 0 errors.

**Not covered:** the "epic finished" line that `closeout.py retire` prints still looks at direct children only; it is recorded on the ticket for the docket-hp7.1 round.

## Merge Danger

**Door:** two-way

**Blast Radius:** board

A hold whose target ticket closed now shows as stale at the next wake-up rather than an hour later, and the Stop hook will ask for it to be acted on.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
