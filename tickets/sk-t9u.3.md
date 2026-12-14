---
id: sk-t9u.3
title: "dispatch: close-out is two commands, publish and retire"
type: task
status: open
priority: 1
parent: sk-t9u
blocked_by: ["sk-t9u.1"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-13
closed: null
close_reason: null
---

## Incident
Close-out was typed by hand about twenty times on 2026-12-13: merge main into the branch, copy the report, write the body, add records, push, open the pull request; after approval verify the answer, merge, sync main, rerun gates, close tickets, clean previews, remove the terminal and its test terminals, remove the worktree, delete the branch. Slips seen: a ticket left 'in progress' after its build was removed (docket flagged it); preview cleanup order varied; the approval check was done by eye.

## Build
- closeout.py publish <ticket>: merges main and stops on conflict; requires the report and pr.md (pr skill template, Try it rule); reruns the repo gate; pushes the named branch; opens or finds the pull request; prints the one line for the owner. Never files a question.
- closeout.py retire <ticket> --close|--keep: requires the pull request merged and, where the merge-approval rule is on, the recorded accept for that URL; syncs main; closes the ticket with a reason or leaves it open with a hold; preview cleanup; removes the build's finished child terminals, its terminal, worktree and branch; never forces.

## Acceptance
- [ ] Unit tests with fake gh, hc and docket for the refusals (unmerged, wrong pull URL, declined, dirty worktree, live child)
- [ ] dispatch Close out steps 6 to 9 shrink to the two commands plus the judgment steps (review, try-it)
- [ ] One real build closed out with it
