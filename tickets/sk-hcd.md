---
id: sk-hcd
title: "Agree and file the tickets that move misplaced dispatch code to docket and foreman"
type: task
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-gmv.2
labels: []
created: 2026-12-26
closed: 2026-12-26
close_reason: "Coordinators agreed the moves (builds/sk-hcd/message-r1..r4.md); order from sk-q-900b8a85d5d85961; filed docket-q9m, fm-lvf, dot-uef (+dot-sz3) and sk-ax0 with cross-repo blockers; owner step sk-s-75f067ee50574496 done, Go set on sk-ax0. No code moved."
---

## For you
The docket, foreman, dotfiles and skills coordinators agree how to split up moving misplaced dispatch code to the repos that own it. The tickets are then filed in each repo, ready for your Go.

## Why now
The accepted audit (sk-gmv.2) found about 6,180 lines of dispatch code that belong somewhere else. sk-gmv closed with no tickets for those moves. 142 of the 384 skills PRs merged from 2026-12-13 to 2026-12-26 were for bug tickets, and many of them fixed this code. You asked for this on 2026-12-26.

## Touches
Planning and ticket filing only:
- A review from each of the four coordinators, saved with this ticket.
- One epic in docket for its moves, unless an open epic fits, with child tickets.
- Tickets in foreman, dotfiles and skills for their parts, with blockers between repos recorded.

## Leaves alone
- All code. This ticket moves and deletes nothing.
- Go on the filed epics and tickets, which only you set.
- What stays in dispatch: launch, fix rounds, publish core, merge checks, retire and the stage log.

## How to check
- Each coordinator's answer is saved, and names a file, ticket or command as evidence.
- Every row in the table below ends as a filed ticket, or has a written reason why not.
- Every filed ticket has all its approval parts and names its blockers. `docket check` passes in each repo.
- You get one docket step listing the epics and tickets that need your Go.

## Risk or cost
Small: coordinator time only. The later moves carry the risk, because foreman's runner, docket and the dotfiles hooks call these scripts by path.

## Visual change
No

## Details
Source: `builds/sk-gmv.2/report.md`, sections "Where code should live" and "Effect on the foreman runner". Line counts are the audit's estimates; it did not read every function body.

| # | Code in `skills/dispatch/scripts/` | Lines | New home |
|---|---|---:|---|
| 1 | `ask.py`, `instruct.py`, `file-design-question.py` | 878 | docket |
| 2 | `go-state.py` | 715 | docket |
| 3 | Slot and capacity-grant code in `launch.py` | 397 | docket |
| 4 | Record and document publishing in `closeout.py` | 336 | docket |
| 5 | `tally`, `validate_result.py`, `repo_factory.py` | 487 | foreman (allowed in sk-q-a64a6cf1c1e68bb4) |
| 6 | Pi, agy, Claude and Codex code plus `model_fallback.py` | 1,317 | its own package inside this repo |

The audit also suggested docket for the gate runner and `coordinator-start`. Owner chat recommended keeping both here, because they start processes and terminals, and glue between Herdr and docket lives in the skills. Coordinators should say if they disagree.

Proposed order:
1. No move starts until skills is settled on foreman's runner (fm-0v5.11).
2. Rows 1 and 2, then 3 and 4, then 5, then 6.
3. For each docket move, docket ships the command first. Skills then switches its callers and deletes the script, leaving a small forwarding script while anything still calls the old path.

Questions:
- **Docket:** which parts of rows 1 to 4 already exist there? What is the right ticket split, and does an open epic fit? Does any row not belong? Does docket-n0r, docket-nwi or docket-p9m conflict?
- **Foreman:** is waiting for fm-0v5.11 right, or can a row go sooner? Which call sites change for each row? Is row 5 one ticket?
- **Dotfiles:** which hooks and services name these scripts, and what must change in the same step? Can the owner-record guards accept docket commands in place of `ask.py` and `instruct.py`?
- **Skills:** what in flight touches these files? Which verify-skill trigger paths change? Is the order right?
- **Everyone:** what would you refuse, reorder or split?

## Notes
- 2026-12-26 user: [instruction a093aab20eed] Target: sk-hcd. Do this yourself as coordinator; it is not a build. The owner asked for the coordinators to be consulted before this work is ticketed. 1) Send the proposal in sk-hcd's Details to the docket, foreman and dotfiles coordinators, ask each for its questions there, and answer the skills questions yourself. They review only and finish current work first. 2) Save each answer with the ticket. Where coordinators disagree on what moves or where, file one docket question with a recommendation instead of choosing. 3) Once agreed, have each repo's coordinator file its own epic or tickets with ordinary docket new, blockers included. 4) File one owner step on sk-hcd listing every epic and ticket that needs Go. Constraints: no code moves under this ticket; do not set Go; no move starts before skills is settled on the runner (fm-0v5.11) unless foreman shows it is safe.
- 2026-12-26 user: [instruction a093aab20eed acting] consulting docket t805, foreman t807, dotfiles t803; skills answers by coordinator
- 2026-12-26 user: Reviews saved: builds/sk-hcd/message-r1.md (skills), r2 (foreman), r3 (dotfiles), r4 (docket). Agreed: each docket move is a chain: docket ships the command; dotfiles guards accept both forms; foreman and skills switch callers and leave a forwarding script (same stdout JSON, exit codes and stderr); dotfiles drops the old name; skills deletes the forwarder. Row 1 splits: ask (reuse and lock in docket question new/step create), instruct (ordinary instruction kind; Herdr lookup stays). Row 2 splits: ready --go fields, stopped builds into docket stalled; /tmp pressure stays out of docket. Row 3: docket slot check; no foreman change. Row 4: docket records plan only; push and PR stay in skills; foreman pin bump (protectedPaths). Row 5: 5a tally to foreman after fm-0v5.11; 5b validate_result after foreman ships a command, a copy stays while coordinator-run repos use the workers; 5c repo_factory refused (only skills calls it). Row 6 after PR 385 and after recheck.py is retired or updated. Stays in skills: file-design-question.py, gate runner, coordinator-start. Open: order of rows 1 and 2, sk-q-900b8a85d5d85961. Found: dot-sz3 (owner chat can run launch.py go and closeout.py tip-merge today).
- 2026-12-26 user: [instruction a093aab20eed done] reviews saved builds/sk-hcd/message-r1..r4.md; order question sk-q-900b8a85d5d85961 answered; filed docket-q9m, fm-lvf, dot-uef (+dot-sz3), sk-ax0 with cross-repo blockers; owner step sk-s-75f067ee50574496
