---
id: sk-xr6.101
title: "closeout.py regate takes --gate-timeout like publish"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "PR 370 merged: closeout.py regate takes --gate-timeout and --admission-timeout like publish."
stage: "end"
---

## For you
`closeout.py regate` takes the same `--gate-timeout` as `publish`, so a regate under load doesn't fail on a fixed 30-minute limit.

## Why now
On 2026-12-24, PR 359's regate (sk-xr6.95) failed: "Command 'python3 .claude/skills/verify-merge-approval/check.py' timed out after 1800 seconds" (`builds/sk-xr6.95/gate-fail-3.log`). Another publish was running and load was about 12. The same gates had passed twice in the publish under `--gate-timeout 5400`. `closeout.py regate --help` offers only `--gate`, so the coordinator can't raise the limit and has to wait for the machine to be quiet.

## Touches
- `skills/dispatch/scripts/closeout.py`: `regate` accepts `--gate-timeout`, passed to the gate runner the way `publish` does.
- Its test in `test_closeout.py`.
- The regate line in `closeout.md` names the flag.

## Leaves alone
The gate runner itself, publish, and the default timeout.

## How to check
- A test shows `regate --gate-timeout N` reaches the gate runner as N seconds.
- The dispatch suite passes on both Pythons.

## Risk or cost
Small. This is a bug fix to an existing script, so sk-gmv.1's rule for new scripts doesn't apply.

## Visual change
No
