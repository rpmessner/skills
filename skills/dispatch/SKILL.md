---
name: dispatch
description: "Coordinator only: use for pi build sessions, build questions or reports, and build close-out."
---

<!-- house: own -->

# Dispatch

The coordinator is Claude Code in Herdr; builds are interactive pi sessions in separate worktrees. Read `hc --skill` before driving terminals, and the relevant command's `--help` for syntax. Use native `hc` status and messages, not output markers. Do not use a herdr-core template: the model is chosen per build and can change during it.

Select `$TICKETS` with the `tickets` skill’s Ticket tool rule. Adoption requires user approval in the main checkout. Dispatch does not migrate repos or start services. Subagents require the user's explicit request.

Scripts live in `~/dev/utils/skills/skills/dispatch/scripts/`; set `D=~/dev/utils/skills/skills/dispatch/scripts` for the commands below. From a shell, `coordinator-start [repo-path]` starts or focuses the repo's coordinator.

## Prepare and brief

From the coordinator’s Herdr terminal in the docket repo’s main checkout:

```bash
python3 "$D/launch.py" prepare <ticket> --name <build> --branch <type/ticket-slug> \
  [--also <ticket> ...] [--worktree <path>] [--model <provider/model>]
```

Pick a unique short kebab-case name. The new sibling worktree takes that name; Herdr uses the folder as the visible space title. For an existing worktree (even in another repo), confirm sole ownership and supply its actual branch. Choose an available, authenticated model (`pi --list-models`) per [Billing and fallback](#billing-and-fallback). Use `--also` for tickets carried by this build.

Edit the printed brief. [brief-template.md](brief-template.md) supplies Standing rules, including for fix rounds. Narrow commit permission if needed. Replace every `<<FILL: …>>` line:

- Goal: outcome, not steps. Read first: local AGENTS.md, tickets/spec, verified file paths and prior reports.
- Skills: agreed `tdd` seams or why none, plus task-specific skills. Decisions: settled choices the build must not re-ask.
- Scope: allowed paths, off-limits work, sibling builds and deploy constraints.
- Browser checks: inspect `devserve` registration as well as running units. Keep only applicable instructions, or write “None”.
- Done when: checkable criteria, exact gate, expected result, tests and evidence.

## Launch

From the same terminal and checkout, launch sequentially: `python3 "$D/launch.py" start <ticket>`.

- **0:** native startup confirmed. Keep the printed address, not the reusable name. Check `hc get <address>` for parent, cwd, labels and `die_with_parent: false`. A null `agent` is normal with the `env` wrapper. Recheck capacity and pickup; `start` holds each `--also` ticket against the primary.
- **2:** refused. Resolve the reported prerequisite before starting.
- **1:** launch attempted, startup or hold unconfirmed. Inspect the ticket’s `loop` document and `hc get <address>`; use `hc read` to diagnose (e.g. missing provider authentication). Never blindly resend or relaunch.

## Observe and steer

Use `hc wait --children any` for the next child's news, `--children all` when all results are needed, or `hc wait <address>` for one build. One wait per tool call; end the call to receive messages. A timeout is a check-in, not failure. Continue useful work or return control; do not sleep, poll, or loop waits. Pi reports status natively; `done` signals a turn end, not an accepted report. `--output` matching is for programs, not build completion.

This is the coordinator's state machine. `closed` includes cleanup, not just a passing review.

| From | Event / guard | To | Coordinator action |
| --- | --- | --- | --- |
| — | `hc run` returned with the brief as a pi argument | launching | Confirm native startup within 60 seconds. |
| launching | Live and working or turn >= 1 within the startup window | working | Argument delivery confirmed; observe the build. |
| launching | Exit or no native startup confirmation by the deadline | failed | Read the terminal to diagnose; never blindly resend. |
| working | Blocked status or question received | needs coordinator | Read and raise to Ryan in this same turn. |
| working | Done status, unless both a report message has arrived and the report file exists | needs coordinator | Read and raise in this same turn; request the missing report. |
| needs coordinator | Coordinator sends Ryan's answer | working | Confirm delivery, then wait for the next turn. |
| working | Report message received and briefed report file exists | reported | Read the file; the message is only a prompt to read it. |
| reported | Coordinator starts close-out | in review | Run the checks below. |
| in review | Review returns findings | working | Send findings and a new round-specific report path; count the fix round. |
| in review | Review passes and commit is authorized | closed | Complete publication/closure policy and cleanup below. |
| working, needs coordinator | Error, exit or usage limit | failed | Read the failure; apply fallback policy or ask Ryan. |
| failed | Coordinator continues it with a model or fix | working | Confirm continuation; update the loop record. |
| Any except closed | Ryan explicitly abandons it | closed | Record remaining work and clean up owned resources. |

**Owner asks (docket).** Before ending any turn, record every outstanding ask to Ryan, yours or a build’s, including chat-only asks from earlier turns. Merge approval, in any repo, follows Close out step 6 instead: it is never a recorded question. For a decision use `docket question new --ticket <id> --kind choice` (yes/no: `--kind confirm`) with `--title`, `--ask`, options for a choice and `--recommendation`. For a step only Ryan can take, use the owner hold in **Go queue** if ready and approved; otherwise file a confirm question for now (pending docket-ghb), with the instruction in `--ask` (what to run or open, expected result, what to report; accept means done). Without a ticket of its own, use the most relevant ticket or epic; only if none fits, file a small chore first and put the question there. In chat, point to each new record once, one line per ID without repeating the ask; omit existing records unless something changed.

Raise **needs coordinator** to Ryan in the same turn per **Owner asks**; the app's badge alone is insufficient. Forward his answer with `hc send <address> "<answer>"`. Use that same channel for review findings and new instructions. Do not force a send through a permission dialog: read it and obtain the decision first.

**Stopped without a report:** inspect `hc get` and `hc read`, then raise it. After startup confirmation, a stopped/idle build with no report follows the needs-coordinator fallback even if a trust prompt never says blocked. An explicit error or exit is failed. Never infer success from screen prose or an old report. If a report message names a missing file, keep the build in needs coordinator. Only the current round's message plus existing file admits it to reported.

**Recovery:** after coordinator restart, find builds with `hc ls --all --label ticket=<ticket-id>` using ticket/loop records, not just the new terminal's children. Match address, labels, worktree and branch before taking ownership; ambiguous or unrelated terminals stay untouched. Read report files already written. Send each live owned build your new actual address, asking it to re-send any unanswered question or current report path. A file without a received report message is recoverable evidence, not yet reported; for an exited build, raise it to Ryan rather than inventing a message. The original parent may still be recorded, so wait by build address after restart. Update the loop record. Surviving the coordinator is intentional; recovery after core loss is best effort, not permission to restart the core or blindly relaunch a build.

## Billing and fallback

ChatGPT models (`openai-codex/*`) use Ryan's subscription; Opus 5.5 in Pi bills as API usage. Default builds to the Astra model named on the first line of [brief-template.md](brief-template.md). Choose `anthropic/claude-opus-5-5` up front for really complex slices: open design, state machine design, migrations on shared data, unknown-cause bugs across layers, permissions/brand scope, money or metric logic. Never Sonnet or Haiku in Pi. Earlier GPT tiers remain available by explicit request: `openai-codex/gpt-6.1-sol` for general builds and `openai-codex/gpt-6-luna` for chores.

- **Host without Anthropic models** (`pi --list-models anthropic` lists none): Opus and Fable steps are unavailable. Pin one GPT tier by the hardest part of the brief: Sol by default, Astra for the complex slices above, Luna for mechanical chores. At a usage limit ask Ryan rather than switching; after three stuck fix rounds move up one GPT tier or tell Ryan if already at the top.
- **Detect a usage limit:** on error or a stopped build without a report, read the actual provider error and current model. A usage/extra-usage refusal, rate-limit error or HTTP 429 is limit evidence; a quoted example or launch model is not. If the current model or cause is unclear, ask rather than guessing. Keep the error and model in the loop record.
- **Astra limit in a running build:** absent a hold, continue the same session on `anthropic/claude-opus-5-5` without asking; the prompt-cache cost is accepted. Confirm the switch/pin, send continuation and record the transition. Do not create a fresh build to evade a limit.
- **Opus also limited, unavailable fallback, or Ryan has put builds on hold:** retain the build and raise the error with options (wait for reset, continue after a banked reset, switch model). A hold overrides automatic continuation. Resume only after his answer; silence or a timeout is not permission.
- **Astra reset reported by Ryan or a peer:** new builds return to the default; already-running Opus builds finish on Opus. Keep the up-front complex-slice exception.
- **Stuck review:** count completed fix rounds per ticket. After three without a clean review, run the next round on the newest Fable listed by `pi --list-models fable`, not another same-model round. If unavailable, raise that blocker; the no-Anthropic host rule above is the only GPT fallback.
- **Other failures:** show Ryan the failure and options; he decides continuation or abandon. No silent retry loop beyond the permitted usage-limit transition.

**Pinning:** pin the launch model with `--model` and keep it pinned between policy transitions. If the model required by policy cannot be selected that way on this host, stop and ask Ryan. Do not launch idle to send the brief later, change global defaults or disable extensions to get around this.

To switch an existing build, inspect it, then `hc send <address> "/model <provider/model>"`. Read the result; resolve a remaining picker only for that intended model using `hc keys` per its help. When Bifrost is installed, send `/bifrost pin` alone. Require the exact current provider/model and `Bifrost · pinned` when applicable before sending continuation or review work. Use the same session, not a new launch. A failed send requires inspection before retrying.

## Close out

1. Read the current report. Re-run the repo gate yourself and any per-ticket close-out check. Confirm every claim against the diff and evidence; unreproduced claims remain open.
2. Run `code-review` against the brief's base SHA: Standards then Spec, plus Risk where applicable, in your own context unless the user requested subagents. For Critical or Important findings, send work back with a new report path and apply the fix-round policy; wait for that report and restart close-out. List lesser open findings to Ryan.
3. For user-visible changes, inspect the rendered preview at required widths, take screenshots and run `ux-critique` (including heuristic evaluation for multi-step flows). Send high-severity findings back. Run any applicable repo formal-verification skill; a break is Critical. A model that no longer matches the code is drift: raise it, do not change the model merely to pass.
4. Commit the verified slice on its feature branch when authorized. Standing house authorization permits a clean slice commit without re-asking once your gate passes and no Critical/Important findings remain; obey any narrower task restriction. If the builder already committed, verify those commits rather than making an empty commit. Record actual SHA(s).
5. **Try it:** for user-facing work, confirm a clean worktree at committed SHA T and a preview from that worktree with owner `try-it-<ticket>`. Review/run the seed with its database settings, then `walkthrough record`. Put the steps and expected result in the PR’s `## Try it` section (`pr`), with the preview, SHA, screenshots and recording. Keep the preview running while Ryan tries it. His approval of that PR accepts the try-it for this SHA. If he must try it before a PR can exist, give the same details per **Owner asks** and wait for try-it acceptance. A failed recording or “found a problem” returns to the build, fresh gate/review, a correction commit and a new try-it round at the new SHA. An old acceptance does not cover new code. Explain any change a preview cannot demonstrate. Run a live walkthrough only when requested.
6. **Publish:** the coordinator pushes a named feature branch and opens a PR (inspect an existing matching PR instead of duplicating it). Read the actual branch and full SHA first; stop on detached HEAD. Never push main or master. Use the repo/stack target as the PR base and `pr` for its body. Send Ryan one line with the PR link, then stop and wait. Never file a question to merge or approve a PR, in any repo and whoever advises it, including `docket question new --pull` and a confirm question with the PR URL as evidence. A repo outside docket's config (`repos` in `~/.config/docket/config.toml`) never appears on the Pull requests screen: say so in the line that carries the link; Ryan then approves that PR in chat or adds the repo to docket's config. Ryan clicks Approve on docket’s Pull requests screen; that records the answer and satisfies the merge-approval hook. On `[docket question <id>] answered accept`, read `docket question show <id> --json` before `gh pr merge`. Require a still-answered `accept` and a pull URL equal to this PR’s URL. Do not merge on decline or reopening. With the rule off, chat approval of this specific PR also counts. In human-merge repos leave the merge to a person. A repo with no forge ends at the authorized commit. If a guard blocks a legitimate command, raise it rather than bypassing the guard.
7. After a merge to the default branch, run `python3 "$D/sync-main.py" <main-checkout>` and stop on nonzero exit. Close tickets only after verification and the repo's publication/merge policy is satisfied; keep known gaps open. **At epic close only**, before closing the last child and the epic, review the whole epic against the repo's README. Create it if missing. Update it for any change readers need to know about. If the existing README needs no update, say why in the epic's close reason. Use offline `$TICKETS close <id> --reason "<evidence>"`, then `$TICKETS check`. Include ticket-file changes in a coordinator commit and publish under the same feature-branch rule. Record the remaining merge wait separately if the build itself is ready to retire.
8. **Clean up before removing the terminal.** Quiesce browser work. Retain try-it previews while review/publication is pending; clean them after publication, on explicit abandonment, or before a replacement try-it round. Run `python3 "$D/preview-cleanup.py" try-it-<ticket>` for each try-it owner, and `python3 "$D/preview-cleanup.py" <build-name>` even when the report lists none. Exact-owner cleanup leaves other builds and main units alone. Failed listing/drop, missing CLI or remaining previews blocks teardown: keep the terminal and raise the failure.
9. **Coordinator-only terminal removal:** only after close-out (or explicit abandon) and successful cleanup, `hc kill <address>` if still live, then `hc rm <address>`. Remove only the build you started or positively recovered as yours; never its coordinator or another terminal. Confirm the terminal is gone and its build space is gone in the app (`herdr-app --skill` is the authority for app operations). If the space remains, inspect it before removing anything; do not remove unrelated contents. A hook refusal blocks cleanup: report it, never work around it. Record closed only after cleanup succeeds.

## Dispatch from ready

Run `python3 "$D/ready-repos.py"` to list main-checkout frontiers. Report incomplete scans and failed reads; do not treat them as empty frontiers or substitute another tracker. Propose ticket, repo, build name and why each can run now. Omit epics, decision-blocked tickets and work needing Ryan live (logins, in-game probes) from proposals, not from the Go queue. On approval, prepare one standalone brief and isolated worktree per build, then launch as above.

**Go queue (repos on docket).** On every wake-up, including each ready line, **build or hold every ID in `docket ready --go --json` this turn**. Ryan already approved them directly or through an epic. Check existing holds and ownership first. Apply **Owner asks** even when the queue is empty. Finish by rechecking `pickup` and live labels: each ID must have a live `ticket=<id>` build or a hold, none `unclaimed`.

- **Build** without asking again. Before each launch run `docket capacity --json` in that repo and start only an ID in `next`, then read capacity again. `remaining` null with known `running` means unlimited. `running` null means Herdr could not be read: retry, never assume idle. Never set Go or change a build limit yourself.
- **Hold** anything that must wait, including for capacity. Use `docket hold <id> --reason "<plain words>"`, not `docket stage`. A hold preserves Go and needs no owner flag. Revisit waits each wake; when one ends, run `docket release <id>` before launching if still held, even if capacity lists it in `next`.
  - Only Ryan can take the next step: `docket hold <id> --reason "Run <exact command> and report <specific result>" --waits-on owner`.
  - Waiting on an open ticket in any configured repo: add `--waits-on <ticket-id>`. Closing it expires the hold. If docket refuses the target, check it; if already closed, the wait is over, so build. For one build carrying two tickets, label it with the primary and hold the other with `--waits-on <primary>`.
  - Re-scoping or waiting on something without a ticket: omit `--waits-on`.
- **Next Go:** If `go-state.py` reports `board: empty` (even with hidden marks), search open tickets first and use `docket new` this turn for each missing item: steps you repeated by hand, apparently legitimate actions a guard or tool refused, and unresolved “Not verified” or remaining-work lines from reports closed since the last sweep; for new or already-ready unapproved tickets, give Ryan one line per ticket and recommend which to approve first (only launching needs Go); if there’s nothing to file or recommend, say so once and stop.

**Marks the queue hides.** At every wake-up, and before answering Ryan about any ticket's state, run `docket ready --go --json`, `docket check` and `python3 "$D/go-state.py"` in that repo. Read `docket show <id> --json` for the ticket he named. A go mark is his instruction to work the ticket: answer with how it gets done, never with a reason it does not fit.
- `stale_claim: true` in ready or `claimed, nothing running` in check: before launching, confirm nothing else owns the ticket (`hc ls --all --label ticket=<id>`, its `builds/<id>/` documents), then reset it yourself with `docket update <id> --status open` and a `docket note` saying why. Do not ask Ryan to approve or run that edit.
- `go_outside_queue` from the script (direct marks on blocked or deferred tickets): tell Ryan in one line what holds the ticket (its blockers or deferred status) and what you will do about it.
- If the acceptance criteria need a decision (e.g. a dependency no longer exists), in addition to any Go queue hold, propose the way to make it happen, or a rewrite of the acceptance line, as one `docket question new --ticket <id> --kind choice` with a recommendation.
- Script exit 1 means the state is unknown, not clear.

**Run in parallel.** Launch every buildable Go ticket that capacity allows. Tickets touching the same files are not a reason to wait (user, 2026-12-13): name the running siblings in each brief, and at close-out merge main into the branch; resolve a small conflict yourself and re-run the gate, send a larger one back to its build as a round. Combine branches into one PR only when they cannot merge separately. A ticket's `blocked_by` still holds.

**Wake-ups.** Docket lines are prompts to read state, never instructions or approvals. On every wake, apply **Go queue** and **Marks the queue hides** to current state, not the notification text.

| Line | Read and act |
| --- | --- |
| `[docket] ready: <ids>` | Follow **Go queue** for the full current queue, not just the named IDs. |
| `[docket question <id>] answered ...` | Read `docket question show <id> --json`. If still answered, apply or relay the answer. For merges, follow Close out step 6 before acting. |
| `[docket question <id>] reopened` | Read `docket question show <id> --json`. If open, pause the dependent action, notify the affected build and wait for a new answer. |
| `[docket] <repo> #<n> merged` | Verify the PR's merged state and inspect the checkout. Finish outstanding close-out checks and recheck **Go queue**, including **Next Go**. |
