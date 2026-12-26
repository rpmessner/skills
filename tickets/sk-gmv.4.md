---
id: sk-gmv.4
title: "Delete the one-time worktree move from worktree_sweep"
type: chore
status: closed
priority: 2
parent: sk-gmv
blocked_by: []
related: []
supersedes: []
discovered_from: sk-gmv.2
labels: []
created: 2026-12-24
closed: 2026-12-25
close_reason: "Merged PR 380: worktree_sweep's one-time --move migration deleted; merged-worktree cleanup unchanged."
stage: "end"
---

## For you
`worktree_sweep.py` drops its one-time `--move` migration, about 130 lines plus tests. The sweep that removes merged worktrees stays.

## Why now
The accepted dispatch audit (`builds/sk-gmv.2/report.md#first-three-deletions-each-one-pr`, item 2): sk-6us added `--move` on 2026-12-20 as "the one-time move" (`recovery.md`). You chose these first steps on 2026-12-24 (sk-q-e282f24dcfeade86).

## Touches
- `skills/dispatch/scripts/worktree_sweep.py`: `move_tree`, `pi_rewrites`, `brief_rewrite`, `dependent_rewrites`, `FileRewrite`, `has_agy_conversation`, `MigrationRefused` and `write_file`, with their tests.
- The `recovery.md` line about the move.

## Leaves alone
The merged-worktree sweep, and worktrees already moved.

## How to check
- First, every tracked repo's worktrees are under `<repo>-worktrees/` (`git worktree list` in skills, docket, dotfiles, form-engine and foreman). If any still need the move, stop and say so.
- The dispatch suite passes on both Pythons.

## Risk or cost
Small; one PR. It's only safe once the move has run everywhere.

## Visual change
No

## Notes
- 2026-12-24 user: Waits on the owner: about 130 worktrees in docket, dotfiles, form-engine and skills are still outside <repo>-worktrees/, and --move is the only code that migrates them
- 2026-12-24 user: Owner answered sk-q-748f470ce107e11b (2026-12-25): delete the --move code anyway; the old sibling worktrees are abandoned or will be cleaned up by hand. Skip the brief's stop-on-siblings check.
