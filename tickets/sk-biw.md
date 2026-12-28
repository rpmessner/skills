---
id: sk-biw
title: "Delete the workflow scripts and use two short pages of rules"
type: task
status: in_progress
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: null
close_reason: null
---

## For you
The workflow scripts go. Agents get a ticket, its goal and two short pages of rules, and work with plain git, docket and Herdr commands.

## Why now
You accepted this on 2026-12-27 (sk-q-e51ad686ef1163be), without a trial first.

## Touches
The dispatch scripts and their tests, the fixed-route checks, the dispatch instructions, and the skills that tell agents to write scripts.

## Leaves alone
The guards against destructive commands, leaked secrets and unapproved merges. `ask.py` and `instruct.py`, until docket's own commands replace them.

## How to check
A new build starts and merges without `launch.py` or `closeout.py`, and neither file exists.

## Risk or cost
Something may still call a deleted script. It fails visibly and git keeps the old code.

## Visual change
No

## Details
Each step is its own pull request, deleting code together with its tests:
- [ ] New builds use `builds/sk-biw/coordinator.md` and `builds/sk-biw/builder.md`. Move both into the dispatch skill in place of its launch, model, queue, recovery and trial instructions
- [ ] Delete the launch side: `launch.py`, `model_fallback.py`, `recheck.py`, `repo_factory.py`, `go-state.py`, `handoff_model.py`, `hc-contract.py`, `hc_version.py`
- [ ] Delete the fixed-route checks: `check_factory.py`, `check_factory_schema.py` and the `verify-factory-stage-log` skill
- [ ] Once the last builds using it have merged, delete the publishing side: `closeout.py`, `loop_record.py`, `merge_queue.py`, `worktree_sweep.py`, `sync-main.py`, `clear_checks.py`, `validate_result.py`, `preview-cleanup.py`, `file-design-question.py`, `docket_contract.py`, `docket_query.py`, and `closeout.md`
- [ ] The `principles` script rule, `encode-lessons-in-structure` and the `lessons` skill stop sending agents to write scripts, checks and hooks. They point to "Build it into the tool" in `~/dev/AGENTS.md`. The script rule's exemption for scripts that already exist goes


## Notes
- 2026-12-27 user: [instruction 0148f8b66ee7] Owner started a plan in chat on 2026-12-27 ("Start the plan"): try six short rules in place of the fixed build route, tracked in sk-biw. Step 1 is to stop adding to the workflow scripts. (1) Finish only running changes that fix lost work or stuck merges: sk-xr6.120, sk-6r4.3, sk-6r4.4, sk-6r4.5. (2) Stop the other script changes at a clean committed point, keep their branches and worktrees, and move the tickets to Backlog with a note naming the branch and commit: sk-xr6.121, .122, .123, sk-0kq.16, .18 (PR 415), .20, sk-04s.16, sk-ax0.12, sk-c63, sk-7hj. If one of them already has an approved, checked pull request ready to merge, merge it rather than waste it, and say so. (3) Move to Backlog the unstarted tickets under sk-xr6, sk-0kq, sk-04s, sk-ax0 and sk-6r4, plus sk-vew. Children of sk-ax0 live in dotfiles, docket and foreman too: pass this on to those coordinators. (4) Before parking sk-xr6.124, check whether today's launcher would start a ticket the owner has paused with docket-8xg.1. If it would, finish that one part and say so. (5) File no new workflow-script tickets unless work is being lost or merges are stuck. (6) Do not delete any script, branch or worktree with unmerged work. Today's route stays in use for everything outside the five trial tickets. The trial's guides come from owner-chat on sk-biw; do not launch anything for sk-biw itself. Reply on this note with what finished, what was parked and where.
- 2026-12-27 user: [instruction 0148f8b66ee7 acting] stopping script work per plan: finishing sk-xr6.120, sk-6r4.3/.4/.5; parking the rest
- 2026-12-27 user: [instruction f9f7fe693bf4] Follow-up to 0148f8b66ee7. docket lets only the owner move approved tickets to Backlog (foreman hit this). Where it refuses, use a hold with the plain reason "waiting for the owner to decide after the sk-biw trial", or leave a blocked ticket unstarted. Do not work around the refusal and do not file an owner step for it. The trial guides are builds/sk-biw/builder.md and builds/sk-biw/coordinator.md in the skills main checkout; please commit them with your next records pull request and leave their text to owner-chat.
- 2026-12-27 user: [instruction f9f7fe693bf4 acting] using holds where Backlog is refused
- 2026-12-27 user: [instruction 0148f8b66ee7 done] Finishing (reviewed; publish one at a time, each needs Approve): sk-6r4.4 (publishing now), sk-6r4.5, sk-6r4.3, sk-xr6.120. Stopped at clean commits, branches and worktrees kept, docket hold 'waiting for the owner to decide after the sk-biw trial' (Backlog refused: owner-only), each with a branch and commit note: sk-xr6.121 85daf790, .122 92306e92, .123 4ad047f3, sk-0kq.16 fb8d16a6, .18 2cfefc82 (PR 415 sent back, not re-approved, so none were merge-ready), .20 b6433ae9, sk-04s.16 66de8fa7, sk-ax0.12 64eb5248, sk-c63 beaeb508, sk-7hj a984f3bc. Unstarted: held sk-0kq.5, .6, .10. Left unstarted because docket refused a hold (not ready-approved): sk-04s.17, .18, sk-0kq.11, .17, sk-ax0.1-.11, sk-vew, sk-xr6.124. sk-xr6.124: today's launcher would not start a paused ticket (new starts need a slot grant), so it isn't built. But go-state.py fails on an unknown 'paused' pickup, so docket-8xg.1 must not ship that pickup before go-state handles it; noted on sk-xr6.124. Passed to t803 dotfiles (dot-uef), t805 docket, t807 foreman. sk-biw held; nothing launched for it.
- 2026-12-27 user: [instruction f3f641ac5b40] The owner accepted sk-q-e51ad686ef1163be on 2026-12-27: delete the workflow scripts now, with no trial. This replaces 0148f8b66ee7 and the trial. (1) Lift the hold on sk-biw and do its Details in order, launch side first, one pull request per step. (2) Stop all 14 unfinished script changes for good, including sk-6r4.3, .4, .5 and sk-xr6.120: publish none of them, keep their branches. (3) Every new build uses builds/sk-biw/coordinator.md and builder.md, which are updated. (4) Of sk-vew, do only what lets docket install itself while scripts still exist; drop it once docket_contract.py is gone. go-state.py is being deleted, so it needs no fix for the paused status. (5) Before deleting the launch side, check with t805 and t801 that no running build still needs a launch.py command; use hc send to wake a build instead. (6) Do not port the deleted code anywhere or write replacements. ~/dev/AGENTS.md now has the rule "Build it into the tool"; read it. (7) Tell the owner plainly if a guard needs one of the deleted files.
- 2026-12-27 user: [instruction f3f641ac5b40 acting] stopped sk-6r4.4 publish before push; executing
- 2026-12-27 user: docket coordinator t805, first build on the new guides (docket-n0r.17, 2026-12-28). What worked: redeem, worktree, brief = builder.md plus facts, hc run with labels. Friction: (1) 'Claim the ticket' names no command; I used 'docket update <t> --status in_progress'. (2) The grant id for 'docket slot redeem' comes from 'docket capacity --json', and the guide doesn't say so. (3) My first start failed because I put --json after '--', so pi got it and exited. The agent never started, and I restarted once. Worth showing the full command: hc run --bg --outlive-parent --json --cwd <worktree> --label ticket=<t> --label herdr.space=<name> --label docket.launch=<id> -- pi --model <m> '<prompt>'.
- 2026-12-27 user: 2026-12-27 coordinator: per the answer to sk-q-0a2cee0d44cc2588: steps 1 and 5 (pages) now; steps 2 to 4 are one pull request once docket's old-route builds and dotfiles dot-qel have merged.
- 2026-12-27 user: 2026-12-27 coordinator: docket old-route builds still to finish before steps 2-4: 4a0, n0r.8, z06, n0r.18, n0r.9, n0r.10, boo.2, boo.14, 8xg.1. Done so far: n0r.7 merged (#632); nwi.70 and nwi.71 stopped and held. Also waiting on dotfiles dot-qel.
- 2026-12-27 user: 2026-12-27 coordinator: step 1 merged in PR 424 (d970f9b2) after the full checks passed at 690a4eb1. Step 5 is PR 425, approved; main merged in as e276a058, full checks running.
- 2026-12-27 user: 2026-12-27 coordinator: docket's old-route publishes also need launch.py review-start until they merge. Still to finish before steps 2-4: n0r.8, z06, n0r.18, n0r.9, n0r.10, boo.2, boo.14, 8xg.1, and 4a0 (published as docket #651).
- 2026-12-27 user: docket coordinator t805: the first full check on a new-guide build (docket-n0r.17) failed on Clippy's lint floor in a test file, after 33 minutes, most of it waiting for a gate slot. builder.md says 'Run the tests for what you changed. Don't run the full checks', so the builder skipped Clippy. Suggest builder.md also asks for the repo's cheap lint, for docket 'cargo clippy --workspace --all-targets -- -D warnings' plus fmt, before reporting.
- 2026-12-28 user: 2026-12-28 coordinator: form-engine fe-8f6.3 also publishes with closeout.py; add it to the builds that must finish before steps 2-4. Gap found by t801: under the plain steps docket can't answer type_prototyping or records_only, because only closeout.py publish records a gate check at the pinned head. Sent to t805 to file as a docket command.
- 2026-12-28 user: 2026-12-28 coordinator: form-engine fe-8f6.3 merged (PR 91); form-engine needs no old script any more. Still waiting on docket's old-route builds and dotfiles dot-qel.
- 2026-12-28 user: 2026-12-28 coordinator: step 5 merged (PR 425, 7c91bcfb). PR 426 (house-guard) approved at 30c3e01f; main merged in as 20ff8ae8, full checks running; merges with or after dotfiles PR 176 (still open).
