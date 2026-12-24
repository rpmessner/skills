---
id: sk-xr6.96
title: "Publish and rounds refuse while the stage log shows an open hold"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: sk-x1e
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "Merged in PR 357 at ed2d563; approved at c844857"
stage: "end"
---

## For you
`closeout.py publish` and `launch.py round` refuse while the build's stage log has a hold with no recovery after it, and say which `loop_record.py event <t> recovery …` command to run first. Today they move the stage anyway, and Foreman then reports a disagreement.

## Why now
2026-12-24, sk-cez:
- Rows 46–47 of `builds/sk-cez/loop.md` held the build in review: waiting for docket to read `~/` paths, then a review verdict.
- When the hold cleared, the coordinator released it in docket and ran a merge round, but logged no recovery.
- The publish at 05:41:46Z moved review → publish while the log still showed it held. Foreman filed sk-x1e.

This kind of coordinator slip can't be seen from the docket hold list. It only shows in the stage log, so the scripts that move the stage are where it can be caught.

## Touches
- `skills/dispatch/scripts/loop_record.py`: a helper that reports whether the last `hold` event has a later `recovery`.
- `closeout.py publish`, `launch.py round` and `resume`: refuse on an open hold and print the recovery command.
- Tests at the CLI seam.

## Leaves alone
`factory/factory.yaml`, Foreman, docket holds and past `loop.md` records.

## How to check
In a test repo, log a hold, then run `closeout.py publish`: it refuses and names the recovery command. Log the recovery and it goes ahead.

## Risk or cost
A wrong reading of "open hold" would block publishes. Fail closed, but name the row so the coordinator can log the recovery and go on.

## Visual change
No
