---
id: sk-zss.6
title: "Publish decides skip-review after gates, so a routing change can log a review nobody ran"
type: bug
status: in_progress
priority: 2
parent: sk-zss
blocked_by: []
related: []
supersedes: []
discovered_from: sk-zss.4
labels: []
created: 2026-12-21
closed: null
close_reason: null
stage: "integrate"
---

## For you
A build that skipped review (a prototyping or personal repo) can still end up with ordinary review stages in its log, with no reviewer having run, if docket's review routing changes between the runner starting the pull request writer and `closeout.py publish` finishing its gates. After this fix publish stops with a clear reason instead of writing stages for a review that did not happen, and the runner table has a path back to review for that case.

## How to check
- `closeout.py gates` calls `review_not_required()` only after the gates pass (closeout.py near line 878). A test changes the fake routing between the start of publish and that read and expects publish to refuse, with no `build -> review` or `review -> publish` rows logged.
- The same test with a failed routing read: publish refuses rather than assuming review happened.
- Runner spec: the two skip rows gain a row from `writing_pr` back to `reviewing` for routing that now needs review; `check_factory` and the stage-log check and mutants pass.
- Reported by foreman's fm-0v5.19 build; foreman rechecks routing just before publish but cannot close the window inside closeout.

## Visual change
No
