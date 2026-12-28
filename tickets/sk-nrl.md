---
id: sk-nrl
title: "verify-merge-approval mutants: one mutant's text no longer matches the installed merge guard"
type: bug
status: closed
priority: 2
parent: null
blocked_by: ["sk-czw"]
related: []
supersedes: []
discovered_from: sk-ujc
labels: []
created: 2026-12-19
closed: 2026-12-20
close_reason: "Fixed by sk-czw (PR 247): its mutant anchors follow the installed merge guard. On main 8009d69, verify-merge-approval/mutants.py exits 0 with 25 caught and none missed."
---

## For you
verify-merge-approval's mutants catch every mutant again, so a real weakening of the merge guard can't slip past as an old miss.

## Why now
The sk-ujc build found mutants.py reports 1 MISSED: 'the guard no longer needs approved true and reason owner_approved'. The mutant's expected old text isn't found in the installed merge-approval.py hook. The same miss happens on main, so the hook in dotfiles changed and the mutant didn't follow.

## Touches
.claude/skills/verify-merge-approval/mutants.py (update the mutant's old text to the current hook), or, if the hook dropped that requirement, raise it with dotfiles' coordinator instead.

## Leaves alone
The hook itself (dotfiles), closeout.py.

## How to check
mutants.py exits 0 with no MISSED against the installed hook.

## Risk or cost
Low. Read the hook diff first: if the check was weakened, that's a dotfiles bug, not a mutant edit.

## Visual change
No

## Notes
- 2026-12-19 docket: Backlog: Created without an approved epic
- 2026-12-20 user: 2026-12-20 coordinator: sk-czw (PR 247, commit 79090ef) updates this mutant anchor, along with two others, to match the installed merge guard. I won't start a build that would conflict with it. Blocked on sk-czw. Close it once mutants.py exits 0 on main after PR 247 merges.
