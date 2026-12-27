---
id: sk-04s.10
title: "A pull request found risky after a skip goes back to the skipped stage"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["sk-04s.3","sk-04s.6"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 408: a PR found risky after a skip goes back to the skipped stage"
stage: "end"
---

## For you
If a stage was skipped because the change didn't look risky, and the pull request turns out risky, the build goes back to that stage before it can merge.

## Why now
Split from sk-04s.3 on 2026-12-26 (its checklist item 3). This must land before any project follows settings (docket-n0r.10). Otherwise a risky change could merge with its review skipped.

## Touches
- `closeout.py` publish: recheck with `docket repo rules <t> --pull <url>` after the PR exists.
- `closeout.py approved`: refuse while a stage skipped as `risky` now applies (sk-04s.6 owns `approved`, so build after it or with it).
- `verify-merge-approval` model.

## Leaves alone
- Projects that haven't moved to settings.
- Stages that always run.

## How to check
A fake docket: review risky, not applying at publish, then applying with `--pull` → publish or approved sends it back to review, and merge is refused until a review is recorded.

## Risk or cost
Medium: it touches the merge path.

## Visual change
No

## Notes
- 2026-12-26 user: docket-n0r.14 (docket's merge guard) refuses the same case: a risky review skip with no review pass at the head, when review applies, with pull show reason review_skipped. Once both land, add a shared test case covering both gates (docket coordinator's suggestion).
