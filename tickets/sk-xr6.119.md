---
id: sk-xr6.119
title: "Two publishes pushing pictures at once both land"
type: bug
status: closed
priority: 3
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Merged in PR 422: picture uploads retry a rejected push"
stage: "end"
---

## For you
When two publishes push design pictures at the same time, the second one rebuilds its picture commit on the new pr-assets tip and lands too, instead of failing at push.

## Why now
docket's coordinator (t805) hit it on 2026-12-27: docket-n0r.6 and docket-n0r.7 published pictures together. The second push to `refs/heads/pr-assets` was rejected as non-fast-forward after its gates passed. Rerunning resumes at push, so the cost is small.

## Touches
- `closeout.py` `publish_design_images`, `picture_commit` and `push_pictures`: on a non-fast-forward rejection, rebuild the commit on the fetched new tip (`picture_commit` already reads the tip) and retry once. The printed Image URLs use the final pin.

## Leaves alone
- Picture verification (`verify_picture`, `assets_tip`).
- Other pushes.

## How to check
A fake remote whose pr-assets tip moves between `picture_commit` and the push: publish retries once and lands, the pin holds both commits' files, and the Image URLs name the new pin. A second rejection fails as today.

## Risk or cost
Low. closeout.py is protected under the owner's pause plan (b93cab516d7c), so this waits in Backlog.

## Visual change
No

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
