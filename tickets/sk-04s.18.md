---
id: sk-04s.18
title: "A failed project step sends the build back before the PR and tells the owner after the merge"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["sk-04s.16"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-30
close_reason: "Dropped by the owner, not delivered (instruction 445abaab8913, Backlog grooming 2026-12-30): it changes workflow scripts that are being deleted, and foreman now does this work."
---

## For you
When a project's own step fails before the pull request, the build gets it back as a fix round. When one fails after the merge, you get a docket notice and the ticket stays open.

## Why now
docket's coordinator (t805), 2026-12-27, from docket-n0r.8's builder. Decision 14 in docket `docs/specs/project-settings.md` and the picked custom-steps design promise both. Today `closeout.py` `run_custom_steps` raises, publish stops with no PR (or the merge stays and the ticket stays open), and that's all. Nothing routes the failure to the build or the owner. Existing tests cover the stop and keeping the ticket open, not the send-back or the notice.

## Touches
- `closeout.py` `before_pull_request_steps`: on failure with a live build terminal, send a fix round with the step's log as findings, as `tip_merge_round` does. With no terminal, say so and leave it to the coordinator.
- `closeout.py` `after_merge_steps`: on failure, send the owner a docket notice naming the step and its log. Use whatever docket provides for owner notices; ask docket's coordinator for the command.
- `skills/dispatch/closeout.md`: the project-steps paragraph.

## Leaves alone
- Which steps run, and their result file (sk-04s.13, sk-04s.16).
- Gate failures.

## How to check
With a fake docket and hc:
- a failing before-PR step sends one fix round citing the step log, and no PR is opened;
- a failing after-merge step keeps the merge, leaves the ticket open and posts one owner notice;
- passing steps send nothing.

## Risk or cost
Medium: the publish and merge path. `closeout.py` is protected under the owner's pause, but this unblocks project settings. Build after sk-04s.13 and sk-04s.16, which change the same step points.

## Visual change
No

## Notes
- 2026-12-27 user: Owner notice command from docket's coordinator (t805), 2026-12-27: docket message new --from <agent> --ticket <id> --title '<step> failed after the merge' --body '<what failed, log path, merge stays, ticket stays open>' --evidence <log path>. An Inbox message, not a step or a question. Notice levels (decision 33) aren't built yet. If only the owner can do the fix, the coordinator files a step separately.
- 2026-12-29 docket: Backlog: Deferred by request
- 2026-12-29 user: Moved to Backlog per owner instruction 347fb87c6806 (sk-q-c1de45b49169500b): the closeout.py code it changes is deleted; it would need rewriting for foreman.
