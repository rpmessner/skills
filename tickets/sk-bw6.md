---
id: sk-bw6
title: "house-guard tests: cover the push hook's ticket-id branch rule"
type: task
status: in_progress
priority: 2
parent: sk-8d0
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-13
closed: null
close_reason: null
---

Reported by the docket coordinator (t1), 2026-12-13. pi/house-guard/test.ts has no cases for the branch rule in ~/.claude/hooks/branch-ticket.py, which block-dangerous-shell.sh calls on a push, so pi enforces it untested. The hook itself is tested in dotfiles (pull request 30).

## Acceptance
- [ ] In a docket repo fixture, a push of a branch with no ticket id is refused
- [ ] A branch carrying another repo's id prefix is refused
- [ ] A branch carrying the repo's own id is allowed
- [ ] The pr-assets branch is allowed
- [ ] node pi/house-guard/test.ts passes (its current baseline has 32 failures: resolve or record them first)

## Notes
- 2026-12-13 user: 2026-12-13: node pi/house-guard/test.ts now passes (all ok); the 32-failure baseline in earlier build reports is gone, so the last acceptance line needs no prior fix.
