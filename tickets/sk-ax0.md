---
id: sk-ax0
title: "Move misplaced dispatch code to the repos that own it"
type: epic
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "All 13 children closed. Dispatch code that belonged elsewhere is gone: owner asks use docket --one-ask (PR 435), orient reads docket ticket-state (PR 437), and the rest was deleted with the scripted route (PR 429). README: nothing changed for a reader (it names none of the removed scripts)."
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
- 2026-12-28 user: [instruction b93cab516d7c done] superseded by f3f641ac5b40 (2026-12-27): the code moves are moot because the scripts are deleted (sk-biw, PR 429). sk-ax0.10 and .11 held, .1-.9 unstarted, sk-ax0.12 stopped for good; sk-0kq.5/.6/.10 held, .11 unstarted, .16 stopped. sk-04s in-progress work stopped under f3f641ac5b40. No Go changed.
- 2026-12-29 user: [instruction 347fb87c6806] The owner accepted sk-q-c1de45b49169500b on 2026-12-29 (close tickets left over from the deleted workflow scripts and old runner). Skills: close as not needed sk-0kq.17, sk-3k1, sk-ax0.2, sk-ax0.3, sk-ax0.4, sk-ax0.5, sk-ax0.7, sk-ax0.8, sk-ax0.9, sk-ax0.10 and sk-ax0.11. Move sk-04s.17 and sk-04s.18 to Backlog; they would need rewriting for foreman. Check each ticket before closing it. If part of it is still useful, leave it open, note why, and tell owner-chat (t109n). Do not write replacement tickets. Leave alone sk-ax0.1, sk-ax0.6, sk-0kq.5, sk-0kq.6, sk-0kq.10 and sk-0kq.11.
- 2026-12-29 user: [instruction 347fb87c6806 acting] checking each named ticket before closing
- 2026-12-29 user: [instruction 347fb87c6806 done] Closed not needed: sk-3k1, sk-ax0.2, .3, .4, .5, .7, .8, .9, .10, .11 (each checked: the scripts or trial.md they change are gone). Moved sk-04s.17 and .18 to Backlog (status deferred, Go cleared; docket raised Go decisions). Left sk-0kq.17 open with a note: reviewer worker still pins claude-opus-5-5. Untouched: sk-ax0.1, .6, sk-0kq.5, .6, .10, .11.
- 2026-12-29 user: [instruction 37521a324b25] Owner, in chat, 2026-12-29: "that whole approval process feels wrong, especially for these projects where I shouldn't even need to approve, they're all personal projects". They are being asked to set docket, skills, dotfiles and foreman to the Prototyping type in docket; only they can do that, and this note does not approve any merge. Prepare for it: Prototyping needs passing checks recorded at the exact head, and current builds write no such record. So for every open and new pull request, after its checks pass, run docket pull record-gate <url> <full head sha> pass <each command run>, and commit builds/<ticket>/gate-results.json with the ticket records, as docket pull record-gate --help describes. Record only checks that really ran and passed at that head. Once docket pull show returns type_prototyping for the pinned head, merge through the normal guard without asking the owner. Until the type changes, Approve still applies. Do not use Personal: it also needs a review entry from the old loop.md, which current builds do not write. Pull requests marked one-way, or touching the shared protectedPaths in factory/factory.yaml, still need Approve. Do not add a script for any of this.
- 2026-12-29 user: [instruction 37521a324b25 acting] reading record-gate; will record passing checks on each PR from now
- 2026-12-29 user: [instruction 37521a324b25 done] Gate records written with docket pull record-gate for PRs 433, 434 and 435 after their full checks passed; gate-results.json committed via records PR 436 (b0373cdb). Standing practice continues for every new PR.
