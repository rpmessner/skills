---
id: sk-xr6.116
title: "Research retire accepts a branch whose commits hold only the reported notes"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 417"
stage: "end"
---

## For you
Retiring an accepted research build works even when the build committed its note on its branch. No one has to delete the branch by hand.

## Why now
On 2026-12-26, docket's coordinator (t805) found that `closeout.py retire docket-std --review` refuses at `check_retire`. The research build committed its note on research/docket-std-graphql-allowance (2 commits), and with no PR, `gh pr view <branch>` fails. The note had already gone through `docket review report` from the main checkout, copied to notes/. The research flow has no path for a branch that holds the note commits.

## Touches
- `skills/dispatch/scripts/closeout.py` `check_retire` for `--review`: accept unmerged commits only when every path they change is a note that's byte-identical in the main checkout. Archive the branch as design rounds do (`archive/<branch>`).
- The research brief or `closeout.md` **Research results**: tell builds to write notes in the worktree and leave them uncommitted, or say that committing is fine.

## Leaves alone
- Retire for real builds: unmerged code still refuses.

## How to check
A research build with two note-only commits, whose notes already match the main checkout → `retire --review` succeeds and archives the branch. A commit touching any other path, or a note that differs → refused, with the path named.

## Risk or cost
Small. The identity check keeps unreported work from being dropped.

## Visual change
No
