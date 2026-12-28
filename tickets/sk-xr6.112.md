---
id: sk-xr6.112
title: "review-start records nothing after a sent-back fix logged at review"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged in PR 397"
stage: "end"
---

## For you
After the coordinator fixes a sent-back PR itself, republishing works the first time, instead of stopping at "no review recorded for this head".

## Why now
On 2026-12-25 the coordinator followed `closeout.md`'s Takeover guidance three times: log `loop_record.py stage <t> --to review`, commit the fix, run `launch.py review-start <t>`. Each publish (PR 386, PR 383, PR 385) stopped with no review at the new head, and each cost a relaunch, plus a full test pass for PR 386. `launch.py review_start` returns at once when the stage is already `review`, so it records nothing for the new head. What worked: `--to correct`, then `review-start`.

## Touches
- `skills/dispatch/closeout.md` → the Takeover paragraph's sent-back sentence (from sk-xr6.105).
- `skills/dispatch/scripts/launch.py` → `review_start`: when the stage is `review` and the branch head differs from the last recorded review, either record review at the new head or refuse with the command to run. Choose one and test it.

## Leaves alone
- The factory's `sent_back` row.
- Legacy builds with no stage log.

## How to check
- A test: stage `review` with a recorded review at an older head, then `review-start` → the new head is recorded (or a refusal that names the fix).
- Replaying the Takeover steps in a test publishes without the error.

## Risk or cost
Small. `launch.py` is shared dispatch code.

## Visual change
No
