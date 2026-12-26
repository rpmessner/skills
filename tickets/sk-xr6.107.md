---
id: sk-xr6.107
title: "Taking back from the runner logs a recovery event, not only a docket release"
type: chore
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: sk-ji4
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Merged PR 379: recovery.md says taking back from the runner logs a recovery event after docket release."
stage: "end"
---

## For you
When the coordinator takes back a ticket the runner held, `recovery.md` says to log the recovery in the build record as well as releasing the docket hold, so foreman sees the takeover.

## Why now
On 2026-12-25 the runner drove skills from 12:45 to 13:10 EST and logged hold events on sk-gmv.4, sk-cmw and sk-gmv.5. The restarted coordinator ran `docket release` but logged no `recovery` event. Foreman then replayed sk-gmv.4's build → review change as "held, hold still recorded" and filed sk-ji4. It's the second coordinator-caused disagreement of the day, after sk-4p5.

## Touches
- `skills/dispatch/recovery.md` → coordinator restart / taking back from the runner: after `docket release <ticket>`, run `loop_record.py event <ticket> recovery --outcome resume --resume-at <stage> …` for each runner hold the record still shows.
- If cheap: `docket release` or a dispatch helper warns when the loop's last hold has no recovery. Say so if this belongs in docket instead.

## Leaves alone
The runner, `factory.yaml`.

## How to check
- `recovery.md` names the step.
- Replaying sk-gmv.4's record with the 2026-12-25 recovery event agrees with the coordinator's move to review.
- `python3 scripts/check.py` passes.

## Risk or cost
Docs, plus an optional warning.

## Visual change
No
