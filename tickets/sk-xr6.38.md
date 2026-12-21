---
id: sk-xr6.38
title: "Publish records the target branch and base SHA in the loop's publish stage"
type: task
status: open
priority: 3
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-20
closed: null
close_reason: null
stage: "integrate"
---

## For you
Docket's collision report can tell which base each build was published against, so it doesn't fall back to 'publication base unknown'.

## Why now
2026-12-20, docket coordinator, from docket-p9m.19.7, where the collision report joins each launch to its PR. closeout.py publish already writes the loop's publish stage with URL, head and time. Docket asks for two more fields in that same stage record: the PR's target branch and the base SHA at publication. They should be structured fields, not a second pull store.

## Touches
skills/dispatch/scripts/closeout.py publish: the publish stage record. skills/dispatch/scripts/loop_record.py, if the stage entry format holds named fields. Tests. Use the exact field names docket-p9m.19.7 reads. The docket coordinator will forward them when that build reports, so check the ticket notes before building.

## Leaves alone
Docket, and the pull records.

## How to check
A CLI test with real git and fake gh: after publish, the publish stage carries the target branch and the base SHA that publish merged and pushed against, under docket's field names. Records published before this change still parse. The stage-log check passes.

## Risk or cost
Small. Docket treats a missing value as 'publication base unknown'.

## Visual change
No

## Notes
- 2026-12-20 user: 2026-12-20 docket coordinator (t4d6), the fields docket-p9m.19.7 reads:
- The existing publish -> merge-approval stage row keeps "at" and "evidence". It gains an optional pull_pin object: {"pull":"https://github.com/owner/repo/pull/123","head":"<full head SHA>","target":"<base branch name>","base":"<full base SHA>"}.
- pull and head must match the row's existing "URL at SHA" evidence.
- Take the pins from the successful publication itself, never from a later head.
- Older rows without pull_pin stay valid. Docket reads their target and base as unknown.
