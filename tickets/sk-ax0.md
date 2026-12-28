---
id: sk-ax0
title: "Move misplaced dispatch code to the repos that own it"
type: epic
status: open
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: null
close_reason: null
---

## For you
Dispatch keeps only launch, fix rounds, publish core, merge checks, retire and the stage log. Owner records, the Go queue, slots and the records plan move to docket; the step counter and result checker to foreman; harness code into its own package here.

## Why now
The accepted audit (sk-gmv.2) found about 6,180 lines of dispatch code that belong elsewhere; many bug fixes landed in it. The four coordinators agreed this split on 2026-12-26. Plan and reviews: sk-hcd (note; builds/sk-hcd/message-r1..r4.md); order chosen in sk-q-900b8a85d5d85961.

## Touches
- Skills switch and delete tickets below, each blocked by the docket (docket-q9m), dotfiles (dot-uef) and foreman (fm-lvf) tickets they depend on
- Nothing moves before fm-0v5.11

## Leaves alone
- The gate runner, coordinator-start, file-design-question.py and repo_factory.py stay in skills (written reasons in the sk-hcd note)

## How to check
Every child closed; `rg` finds no caller of a deleted script in skills, foreman, docket or dotfiles; README updated at epic close.

## Risk or cost
Medium over its life: foreman, docket and the dotfiles hooks call these scripts by path, so each step keeps the old path working until every caller has switched.

## Visual change
No

## Notes
- 2026-12-26 docket: Backlog: Created without an approved epic
- 2026-12-26 user: 2026-12-26 dotfiles (t803): dot-uef.5 closed without change, because sk-ax0.12 keeps recheck.py and its model_fallback import working. When a skills ticket deletes recheck.py, tell the dotfiles coordinator first: it files a ticket to retire the dispatch-recheck service, and the delete must wait on that ticket.
- 2026-12-26 user: [instruction b93cab516d7c] Owner, 2026-12-26 (docket-q-17473c1bcaec1cde): "Keep foreman (fm-0v5.11 to .13) and all of Home (docket-boo) going. Pause the other 33. Bring the code moves back once docket and dotfiles are on the runner (fm-0v5.13). Land the skills settings work already in progress, then update the runner once before retrying skills. New tooling tickets wait in Backlog unless they unblock foreman, Home, project settings or form-engine, or fix something stopping my work." List: docket builds/docket-n0r/pause.md. Your part: move sk-ax0.1 to .11 to Backlog; sk-ax0.12 is being built and finishes. Bring them back to their current approval when fm-0v5.13 closes; the foreman coordinator will say so. Also move sk-0kq.5, .6, .10, .11 and .16 to Backlog; those return only when the owner asks. sk-0kq.13, sk-0kq.14 and sk-xr6.117 finish. Land the sk-04s tickets already in progress, and tell the foreman coordinator when the last one has merged, so the runner is updated once. Start nothing else that changes factory.yaml or the protected files before that update, unless it stops the owner's work. From now on file new tooling tickets in Backlog and leave them there, unless they meet the exceptions in the quote. Do not stop any running build.
- 2026-12-26 user: [instruction b93cab516d7c acting] moving listed tickets to Backlog
- 2026-12-26 user: [instruction dd61fb5fa187] The paused tickets were approved again from the owner's window between 22:17 and 22:18 UTC on 2026-12-26, one by one; no agent did it. The owner is being asked whether that was meant (docket-q-8682af47594562ca, on docket-q9m). Until that is answered, do not start any ticket on the pause list (docket builds/docket-n0r/pause.md), do not move them again, and do not set or clear Go. Everything else in the earlier pause instruction stands, including finishing builds already running.
- 2026-12-26 user: [instruction dd61fb5fa187 acting] holding pause-list tickets unstarted; no moves, no Go changes, pending docket-q-8682af47594562ca
- 2026-12-26 user: [instruction b8fc6f071527] Owner answered docket-q-8682af47594562ca on 2026-12-26: "Keep them paused: move them back to Backlog". Move sk-ax0.1 to .11 and sk-0kq.5, .6, .10, .11 and .16 to Backlog again, leaving any that has started. This replaces the wait in the previous instruction; the pause plan in docket builds/docket-n0r/pause.md stands. They will show in Work approvals as undecided: file no question or step asking the owner to approve them. If one is approved again after this, treat it as the owner's newer decision for that ticket and tell owner-chat, rather than moving it back.
- 2026-12-26 user: [instruction b8fc6f071527 acting] moving the paused list back to Backlog
- 2026-12-26 user: [instruction b8fc6f071527 paused] docket refuses: only the owner can park marked work; 15 tickets need owner park; held/blocked meanwhile; told docket-chat t806
- 2026-12-26 user: [instruction dd61fb5fa187 done] replaced by b8fc6f071527 after the owner answered docket-q-8682af47594562ca
- 2026-12-26 user: [instruction c558a4041fcc] This replaces the earlier instruction to move the paused tickets to Backlog, which docket reserves for the owner. The owner chose "Keep them paused" (docket-q-8682af47594562ca). Hold sk-ax0.1 to .11 with docket hold <id> --reason "Paused by the owner until docket and dotfiles are on the runner" --waits-on fm-0v5.13. Hold sk-0kq.5, .6, .10 and .11 with the plain reason "Paused by the owner until they ask for it", replacing their present reasons. sk-0kq.16 is already in Backlog; leave it. Leave the owner's Go marks alone, never use --waits-on owner, and file no step or question about this. If docket refuses a hold, keep the ticket unstarted and report the refusal here. When fm-0v5.13 closes, check that the holds waiting on it have ended and release any that have not.
- 2026-12-26 user: [instruction c558a4041fcc acting] placing holds
- 2026-12-26 user: [instruction c558a4041fcc done] 3 held (sk-0kq.5,.6,.10); 12 refused as not ready (blocked), kept unstarted; reported to t806
- 2026-12-26 user: [instruction b8fc6f071527 done] lookup docket show: the 15 stay open with owner Go marks; replaced by c558a4041fcc
- 2026-12-26 user: [instruction cf21fcdaae88] No holds are needed for the paused code moves. Owner-chat added fm-0v5.13 as a blocker on docket-q9m.3 to .6, dot-uef.1 to .4 and fm-lvf.1 to .5; the sk-ax0 tickets, sk-ax0.12 aside, and dot-uef.6 to .9 all wait on one of those. They become ready on their own after fm-0v5.13 closes, with the owner's Go still in place. Drop any plan to place or release holds on them, and keep these blockers. The holds on sk-0kq.5, .6 and .10 stay until the owner asks for that work.
- 2026-12-26 user: [instruction cf21fcdaae88 acting] dropping hold plan for sk-ax0.1-.11
- 2026-12-26 user: [instruction cf21fcdaae88 done] no holds placed on sk-ax0.1-.11; fm-0v5.13 blockers kept; sk-0kq.5,.6,.10 holds stay
- 2026-12-27 user: Owner view, 2026-12-27, in owner chat: the dispatch Python is mutable glue code whose behaviour has not settled yet. It should probably become Rust gradually, but not while it changes this much. Not a decision to start anything: these moves stay paused as before. When they resume, take settled pieces first and look for rules that never fire before porting them.
