---
id: sk-zss.7
title: "Merge notice names the rule that allowed it; no Approve wording on a no-review publish"
type: bug
status: closed
priority: 2
parent: sk-zss
blocked_by: []
related: []
supersedes: []
discovered_from: sk-zss.5
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "Merged in PR 361 at e4abf7f0; approved at fa02183"
stage: "end"
---

## For you
The Inbox notice for a merge without your Approve names the rule that allowed it: "Merged by the prototyping rule" for a prototyping project, "Merged by the personal rule" for a personal one. On those routes publish no longer says the pull request waits for your Approve.

## Why now
2026-12-24, the sk-zss.5 live trial (form-engine fe-irb.4, PR 55, verdict `type_prototyping`) worked end to end, with two wording faults:
- `closeout.py` `file_merge_notice` hardcodes `title = 'Merged by the personal rule'`, so the prototyping merge's notice (m-f3f436a222ff65127b93432c6f2aabd8) was misnamed.
- publish logged "pull request open for the owner's Approve" and printed "Review in docket's Pull requests screen", which a no-review route doesn't need.

## Touches
- `skills/dispatch/scripts/closeout.py`:
  - `file_merge_notice` takes the verdict reason and titles the notice from it.
  - Its dedupe key keeps matching by evidence URL, so an earlier notice with the old title isn't filed again.
  - publish's Approve wording is skipped when review routing says no review is needed.
- `test_closeout.py`.

## Leaves alone
- The merge guard and docket's verdicts.
- The `records_only` route.
- The notice body: link, head, revert.

## How to check
In tests:
- a `type_prototyping` merge files "Merged by the prototyping rule";
- a `type_personal` merge files "Merged by the personal rule";
- a publish on a no-review route prints no Approve line.

## Risk or cost
Low; wording only.

## Visual change
No
