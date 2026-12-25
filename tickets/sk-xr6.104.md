---
id: sk-xr6.104
title: "Skills moves to runner drive: house.yaml runner: drive"
type: task
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-25
close_reason: "Merged PR 375: house.yaml x-house.runner: drive; check_factory accepts watch|drive; repo_factory prints it. Driving starts when no skills coordinator is live."
stage: "end"
---

## For you
Foreman's runner drives the skills go queue whenever no skills coordinator is running. You start or end the coordinator to switch between the runner and me.

## Why now
fm-0v5.11 ("skills moves to drive"): the runner met its Phase W bar (18 of 10 followed, the last 5 agreed), and you answered fm-q-8af9bc5f1b3dc413 to count it. Foreman shipped PR 37 (2c7ab1e), which puts this repo's `house.yaml` build notes into the briefer packet. The foreman coordinator (t807) asked for this ticket on 2026-12-25.

## Touches
- `.factory/imports/house.yaml`: `runner: drive` under `x-house` (`docs/specs/factory-runner.md` decision 35; a missing key means watch).
- If needed, `workers.include` there: today it lists `coordinator` and `builder`. Check whether `launch.py worker` needs `briefer`, `reviewer`, `writer`, `presenter`, `answerer`, `recovery` and `follow-up` listed to start them in skills, and add them if so.

## Leaves alone
`factory/factory.yaml`, foreman, and the coordinator procedures.

## How to check
- `python3 scripts/check.py` accepts the key, and `python3 skills/dispatch/scripts/repo_factory.py` reads it.
- `launch.py worker` can start each worker the runner uses in skills, or the report names what blocks.
- After merge, with no skills coordinator live, the runner takes the go queue (decision 26). The runner needs 5 driven builds from select to end with no missing-rule hold.

## Risk or cost
Driving starts only once this merges and the skills coordinator has ended. Starting a coordinator again moves skills back to watching.

## Visual change
No
