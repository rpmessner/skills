---
id: sk-biw
title: "Delete the workflow scripts and use two short pages of rules"
type: task
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-28
close_reason: "All five Details steps merged: guides into dispatch (PR 424), principles/lessons point to Build it into the tool (PR 425), and the launch side, fixed-route checks and publishing side deleted in one PR (PR 429, b9c76bfe), plus instruct.py now that docket instruction replaces it. sk-vew merged and closed. No README change beyond what PRs 424, 425 and 429 made."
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
- 2026-12-28 user: 2026-12-28 coordinator: dotfiles dot-qel merged (PR 176, 92a7f68); t803 confirms the Stop hooks are unregistered and dispatch-recheck.service is removed. Dotfiles no longer blocks steps 2-4. PR 426 is approved; it merges once its full checks pass.
- 2026-12-28 user: 2026-12-28 dotfiles t803: a guard refused a step of the coordinator guide. docket pull show https://github.com/rpmessner/dotfiles/pull/177 --json returned approved:false, reason:'review_skipped' for owner-approved head 4f8e5ff (dot-qel records PR, branch chore/dot-qel-records). dot-qel has no loop.md because it was built without launch.py, so the merge guard refuses the merge. Asked t805 whether this is docket's fail-closed path and what a sk-biw build must record.
- 2026-12-28 user: 2026-12-28 coordinator: docket-z06 merged (#655) and is retired from the old route. Still to finish before steps 2-4: n0r.8, n0r.18, n0r.9, n0r.10, boo.2, boo.14, 8xg.1, 4a0 (#651).
- 2026-12-28 user: 2026-12-28 coordinator: PR 426 (house-guard companion) merged at 20ff8ae8 after full checks passed and docket returned approval_carried. Records PR 427: main merged in as 70c88d62, full checks running.
- 2026-12-28 user: [instruction f9f7fe693bf4 done] both guides committed as notes/2026-12-28-decision-sk-biw-{coordinator,builder}-guide.md in records PR 427 (merged 21a20f8a); text unchanged
- 2026-12-28 user: 2026-12-28 coordinator: docket installed from main cf23ff9f (contract v2, #653 missing-loop fix). The review_skipped refusal t803 hit on dotfiles PR 177 is fixed; 177 now reads owner_approved. No deleted file was involved.
- 2026-12-28 user: 2026-12-28 coordinator: docket-8xg.1 merged (#659, contract v3), retired from the old route. Still to finish before steps 2-4: n0r.8, n0r.18, n0r.9, n0r.10, boo.2, boo.14, 4a0 (#651). sk-xr6.124 (go-state paused) closed unbuilt per f3f641ac5b40 item 4.
- 2026-12-28 user: 2026-12-28 coordinator: guard dependency (f3f641ac5b40 item 7): docket's install preflight requires the launcher declaration that docket_contract.py writes, with no override in the scheduled updater. t805 filed docket-euh.7 (drop the Dispatch launcher from docket's consumer list and preflight), Backlog until the owner's Go, to merge after the steps 2-4 deletion PR. Until then t805 installs by hand with --accept-behind launcher. No v3 declaration (launcher doesn't handle paused). Old-route builds still to finish per t805: 4a0, boo.14, n0r.9, n0r.10, n0r.8, nwi.65, nwi.66.
- 2026-12-28 user: [instruction 0193c7000cd9] From owner-chat, 2026-12-28. The owner said, verbatim: 'you can jus tmerge things to skills/dotfiles/docket, don't let that block anything'. Don't wait for the owner on skills pull requests. Merge through the guard at the pinned head; don't bypass it. Pull 399 is already owner_approved but has conflicts: fix and merge it. For pulls with no Approve, the guard needs the project type to be Personal, which only the owner can set; the docket coordinator is filing that one step for all three repos. Protected paths (factory/, closeout.py, loop_record.py) still ask for Approve even then, so put the script deletion in as few pull requests as is sensible. Also: docket reads the project types and protected paths from factory/factory.yaml here. sk-l7t replaces that file, so it must keep that table until docket holds it itself, or these merges stop working.
- 2026-12-28 user: [instruction 0193c7000cd9 acting] reading PR 399 to fix conflicts and merge
- 2026-12-28 user: 2026-12-28 coordinator (0193c7000cd9): PR 399 resolved by merging main (20 ticket conflicts, main's newer side taken; tree now identical to main and to checked 8edb4f2b), pushed 9dc8f67e. docket pull show: approved:false, reason stale (conflicted merge doesn't carry). Waiting for the owner to set skills' project type to Personal (step t805 is filing); then merge through the guard at 9dc8f67e. Steps 2-4 stay one PR (protected paths still need Approve).
- 2026-12-28 user: [instruction 0193c7000cd9 done] PR 399 conflicts fixed (main side), owner_approved at 9dc8f67e, merged; sk-l7t noted to keep the factory.yaml table; deletion stays one PR
- 2026-12-28 user: 2026-12-28 coordinator: docket-nwi.66 merged (#639), retired. Old-route builds left before steps 2-4: 4a0, boo.14, n0r.9, n0r.10, n0r.8, nwi.65.
- 2026-12-28 user: 2026-12-28 coordinator: docket-4a0 (#651), n0r.8 (#654), nwi.65 (#638) merged and retired. Old-route builds left before steps 2-4: boo.14 (#652), n0r.9 (#633), n0r.10 (#648).
- 2026-12-28 user: 2026-12-28 coordinator: docket-euh.7 is docket PR 660 (contract v4, launcher dropped from install preflight); t805 merges it after the steps 2-4 deletion PR merges. Tell t805 when it does.
- 2026-12-28 user: 2026-12-28 coordinator: docket-n0r.9 merged (#633), retired. Old-route builds left: boo.14 (#652), n0r.10 (#648).
- 2026-12-28 user: 2026-12-28 coordinator: docket-boo.14 merged (#652), retired. Only old-route build left: n0r.10 (#648).
- 2026-12-28 user: 2026-12-28 coordinator: only n0r.10 (#648) left on the old route. Steps 2-4 build started early as round 2 of t1062 (brief-r2.md, branch chore/sk-biw-2-4-delete-scripts); the PR merges only after n0r.10.
- 2026-12-28 user: 2026-12-28 foreman t807: nothing live in foreman calls the dispatch scripts, but foreman's old runner code and tests (lib/foreman/runner/*.ex, tally.ex, runner/tally/factory_snapshot/factory_generator tests) run the real launch.py, closeout.py, loop_record.py, instruct.py and check_factory.py from FOREMAN_SKILLS_CHECKOUT, and factory.pin pins factory/factory.yaml, so the deletion would break foreman's mix precommit. t807 deletes that old runner as the next fm-2hj slice and still runs the old scripts by hand for foreman builds. Steps 2-4 PR now waits for: docket n0r.10 (#648) and t807's word that foreman's old-runner deletion merged.
- 2026-12-28 user: 2026-12-28 coordinator: steps 2-4 are PR 429 (eaffa714), reviewed: 95 files, -39,720; instruct.py also deleted (docket instruction replaces it); verify-merge-approval shrunk to the dotfiles guard; factory.yaml kept. Merge only after docket n0r.10 (#648) merges and t807 says foreman's old runner (fm-2hj) is deleted; then merge main, run the full checks, merge, and tell t805 (for docket PR 660) and t807.
- 2026-12-28 user: 2026-12-28 coordinator: docket-n0r.10 merged (#648); docket has no old-route builds left. PR 429 now waits only on foreman fm-2hj (old runner deletion), per t109g.
- 2026-12-28 user: 2026-12-28 docket t109m (builder.md suggestion, no ask): a docket build's before and after pictures came from different binary profiles (the after was a workspace-test build with a different Herdr client mode), so the footers differed and the comparison showed noise. Suggest builder.md say: capture both sides from the same normal build profile and an isolated endpoint.
- 2026-12-28 user: [instruction fc7dfa02ca20] Answer to t109p on the builder.md suggestion (before and after pictures from the same build profile and an isolated endpoint): leave builder.md unchanged. It is one incident, the detail is specific to docket, and ~/dev/AGENTS.md says to add a rule only when the owner asks for one. The docket coordinator can put it in the brief for a docket build that needs before and after pictures. Owner-chat has told the owner about the suggestion. No other action; PR 429 is unaffected.
- 2026-12-28 user: [instruction fc7dfa02ca20 seen] read
- 2026-12-28 user: [instruction fc7dfa02ca20 acting] passing to docket coordinator
- 2026-12-28 user: [instruction fc7dfa02ca20 done] builder.md left unchanged; told docket coordinator t109m to put it in docket build briefs that need before/after pictures
- 2026-12-28 user: 2026-12-28 foreman t109g: foreman's old runner deleted (foreman PR 47, 76fda4d); foreman checks no longer read FOREMAN_SKILLS_CHECKOUT, and no foreman build uses the old scripts. PR 429's last wait is cleared. Main already in 429 (eaffa714); full checks running.
- 2026-12-28 user: [instruction f3f641ac5b40 done] sk-biw steps 1-5 merged (PRs 424, 425, 429); 14 script changes stopped with branches kept; sk-vew limited to the v2 declaration (PR 428); launch-side checks done with docket (t109m) and form-engine (t801); foreman t109g and dotfiles t109j confirmed no use; guard dependency (docket install preflight) reported and fixed in docket PR 660
