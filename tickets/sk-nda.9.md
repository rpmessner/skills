---
id: sk-nda.9
title: "closeout.py output: print one line per step, not the raw JSON of docket and hc; update the pull request when pr.md changes"
type: task
status: open
priority: 3
parent: sk-nda
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-13
closed: null
close_reason: null
---

## Incident
2026-12-13: 'closeout.py retire' printed the whole ticket JSON from docket close and the whole terminal JSON from hc get between its own lines; the coordinator filtered it with grep to read the result. Separately, pr.md was corrected after publish (pull request 45) and had to be pushed to the pull request by hand with gh pr edit; the branch copy stayed stale.

## Build
- Each step prints one line (step, target, result); child output is shown only on failure.
- 'publish' rerun on an open pull request whose pr.md differs updates the body and the branch copy.

## Acceptance
- [ ] Tests for both; a real retire reads as about ten lines
