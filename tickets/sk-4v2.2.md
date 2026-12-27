---
id: sk-4v2.2
title: "Keep check results and failure logs out of git"
type: feature
status: closed
priority: 2
parent: sk-4v2
blocked_by: ["sk-4v2.1"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged in PR 398: check results and failure logs stay out of git"
stage: "end"
---

## For you
Check results and failed-check logs stay on the machine that made them and are cleared after a while. Tickets, specs, briefs and reports are still committed.

## Why now
The docket checkout has 737 build files that were never committed, mostly stage logs, check results and failed-check logs. Few are worth rereading.

## Touches
- Which build files git ignores, and which ones close-out publishes
- Clearing old check results and failure logs

## Leaves alone
- Records of builds that have not finished or merged
- The proof that a pull request passed its checks
- Files already in history

## How to check
Finish a build whose checks failed once: the logs are on disk, git status does not list them, and the pull request still shows its checks as passed.

## Risk or cost
Docket and close-out read check results to decide whether an earlier pass still counts. Clearing them too early would mean running checks again.

## Visual change
No

## Details
- [ ] Lists every reader of check results and stage logs before anything is ignored or cleared
- [ ] Stage logs stay in history unless every reader has another source; if so, that is a question for the owner first
- [ ] Clearing waits until the ticket is closed and its pull request merged
- [ ] Cleared after 14 days, until the project settings cleanup time exists; then it follows that

Agreed in docket-q-491c792d846b3215. Measured in the docket checkout on 2026-12-25.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
