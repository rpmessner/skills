---
name: orient
description: "Coordinator start-of-session assessment, including when resuming a conversation or asked for /orient."
---

<!-- house: own -->

# Orient

Give a brief assessment from live reads, then recommend one next step. On **every invocation**, including a resumed conversation, re-read the sources below; earlier context and handoffs are leads, not evidence.

Read-only except the capture-only ticket filing in step 6: no launches, terminal input, labels, ticket edits, fetches, commits, pushes or repairs. Recommend actions; wait for the user's answer before switching workflows. REQUIRED: read `hc --skill`, `herdr-app --skill`, and the `tickets` skill to select `$TICKETS` separately for each repo. Inspect warnings as well as exit status: a failed or incomplete read is **unknown**, not empty.

## Repo roles

Resolve `$HC_TERMINAL_ID` with `hc get`. Match each live `labels.role` by machine, resolved main checkout and coordinator `labels.scope` (absent = repo), never name; exclude builds and scratch terminals. Report both addresses or gaps; ambiguous roles stay unknown. Both `owner-chat` and `issue-chat` skip filing capture-only tickets in step 6; `coordinator` follows step 6 as written. Compare instruction notes with loop outcomes, then lead the answer with:

- `owner-chat`: outstanding owner decisions, pending instructions, what changed and one next action.
- `coordinator`: unhandled instruction notes, live builds, missing reports, waits, available slots and review state.

## Gather

1. **Live terminals and app.** Record the observation time and read both sources independently:

   ```bash
   date -Is
   docket coordinator --json
   hc ls --json
   herdr-app ls
   herdr-app status
   ```

   Match coordinator entries by main checkout path. For `source: covered` with `warning`, quote it beside the repo in **Live state**, not as a failed read. `source: parked` needs no address. List parked repos only on the **Parked** line, never under **Needs you**, unknowns or failed reads. Only the owner parks or brings back a repo; never ask for its return.

   For every listed terminal, read `hc get <address> --json`: record address, name, `labels.ticket`, `labels.herdr.space`, parent, cwd, state and native status. `hc ls` JSON omits labels; `--label ticket=<ticket-id>` filters an already-known ticket, not all builds. Builds use the ticket label and coordinator parent from `dispatch`; do not filter by agent name (`env` or a null agent can be a valid build). Preserve machine-qualified addresses.

   **Issue chats:** Separate `role=issue-chat` before matching builds, including in history and readiness checks. Its ticket label never establishes build ownership. List each live chat by address and ticket; check `$TICKETS show <ticket-id> --json` in its main checkout and flag a closed ticket's chat as **stale**.

   Match app spaces/tabs/panes to core terminals by address, not display name. A live terminal without an app pane can be hidden, not failed. App unavailability leaves presentation unknown, not terminal state. Account for all terminals as builds, issue chats, repo coordinators, the global coordinator (`role=global-coordinator`), other programs or unclassified; ambiguous ownership stays unclassified. Flag any live `ticket=` build terminal (excluding `role=issue-chat` and `scratch=1`) with no `herdr.space` label under **Needs you** as missing its Herdr space (invisible in the app). Finish with core/app read results and a location or explicit gap for each build.

2. **In flight and Needs you.** Native `state` (`live`/`finished`) and status (`working`, `idle`, `done`, `blocked`, `error`, or absent) are separate from workflow progress. A done turn is not an accepted report. Read `hc read <address> --lines 80` when a question, stopped build or failure needs explanation; incomplete history is a gap, and screen prose does not replace native status.

   Read the ticket and its loop/brief/current report in the main checkout using offline `$TICKETS show <ticket-id> --json` and `$TICKETS doc path`. Match recorded address, labels, worktree and branch; do not restrict recovery to the current coordinator's children. For a recorded build absent from the live list, run `hc ls --all --label ticket=<ticket-id>` and inspect each matching address. Missing/finished builds are follow-up work, not permission to relaunch.

   Read referenced report files and `git -C <workdir> status --short`. Distinguish a current report message plus existing file from a file alone, an old report, unreviewed work, reviewed-but-uncommitted work and committed work. If no current source establishes review status, say unknown. Follow-up that requires re-announcing a coordinator address belongs to `dispatch`, not this assessment.

   For outstanding owner asks in chat or a handoff in a docket repo (except merge approvals), check `docket question ls --json` and `docket step list --json` against `tickets` → **Owner asks**. For recorded waits, read `docket ticket-state --json` in switched projects and `docket hold --list --json` in unswitched projects. Under **Needs you**, mark asks with no matching record **unrecorded** (unknown if reads failed). Do not file them during orient.

   Under **Needs you**, surface blocked/error states, explicit questions, stopped builds without a current report, and ownership/report discrepancies. Include the terminal, ticket, evidence and decision needed; order by observed timestamp where available, otherwise mark age unknown. Finish with every build and outstanding report accounted for. If the successful scan finds no live builds and no unclassified possible builds, say **No builds running**; still run every remaining step. Otherwise state the count and any classification gaps.

3. **Frontier.** From the main checkout run `docket ticket-state --all-projects --json`. Use `.projects[].root` to find configured projects; this is not a scan of every checkout under `~/dev`, and the ticket states are not the ready list.

   Filter parked checkouts out of all scan results (including failures) before counting or recommending work. Skip further repo reads for them.

   Inspect each project's `error` and `warnings` even if the command exits zero. Keep healthy repos on a partial scan and name the affected repo and read as **unknown**, not empty. If the whole scan fails, mark project discovery unknown and continue independent reads for known checkouts.

   In each project's main checkout, read `docket ready --json` for the frontier. Name any failed or incomplete ready read as **unknown** for that repo.
   - **Switched** (`tickets/.board-cutover.json` exists): `ready` lists cards saved in Ready. Read `docket capacity --json` for slot grants. Report Ready cards separately from this repo's grants in `.granted[]`; list grants that the coordinator can act on under **Needs you**.
   - **Unswitched:** also read `docket ready --go --json`. Report each approved ID’s `pickup` and any hold reason. List every `unclaimed` ID under **Needs you** for the coordinator. Report `stale_claim: true` from `docket ready --json` or `claimed, nothing running` from `docket check` for the coordinator to verify, never Ryan.

   Group ready tickets by repo and parent epic; use local `$TICKETS show <parent> --json` where a parent title or ancestry is needed, with “Unparented” for no parent. Inspect the candidate's full ticket before recommending it. Exclude epics from executable work. Cross-check readiness with active terminals/worktrees and pending decisions: main-checkout tickets may still be open while a build owns them elsewhere. Label these as already in flight, not new launch candidates.

   Orient neither launches nor records waits. Finish with totals, epic groups and a concrete available pick (or explain why none is available).

   **Map cards:** for each open `wayfinder:map` epic (`docket ls --type epic --json`, not closed), take its frontier from `docket ready --json`: children whose `parent` is the map. If the first frontier ticket is `wayfinder:grilling` or `wayfinder:prototype`, or a `wayfinder:task` whose body says the owner acts, and `docket step list --json` has no open step whose `ticket` is the map, list the map under **Needs you** as waiting on the owner with no card. The map session files the card (`wayfinder` → Owner step). Orient files nothing. A failed read is unknown, not empty.

4. **Unpushed.** For repos discovered above, plus repos/workdirs seen in terminals, read:

   ```bash
   git -C <repo> worktree list --porcelain
   git -C <repo> for-each-ref --format='%(refname:short) %(upstream:short) %(upstream:track)' refs/heads
   git -C <repo> rev-list --count '<upstream>..<branch>'
   ```

   Use the last command for each branch with an upstream, substituting the observed refs. Summarize ahead counts per repo **and branch**; do not sum overlapping branch histories. No upstream, gone upstream, detached HEAD or failed read means publication status unknown, not zero. Counts are against locally cached remote refs; do not fetch to refresh them. Finish with every scoped repo accounted for and that freshness caveat.

   **Coordinator history:** Read `hc ls --all --label role=coordinator --json` once. For each scoped repo, match resolved launch `cwd` to its main checkout and compare finished terminals within each scope by `hc get <address> --json` → `finished_ms`. If the latest ended unexpectedly, include `<repo>: last coordinator <address> ended by hang-up at <time>` (or `termination`) in **Live state**. Note any live replacement; otherwise say whether resume is available. Inspect only the final footer for unlabelled sessions; never run screen text.

5. **Stale try-it previews.** Read `devserve ls --json`. For each preview whose owner is `try-it-<ticket-id>`, resolve the ticket's main checkout with `$TICKETS doc path report <ticket-id> --json` in the ticket repo, then read `$TICKETS show <ticket-id> --json` there. A closed ticket makes its preview stale; retain previews for open/in-progress tickets, including committed work awaiting acceptance. Report unit, owner, ticket and reason for each stale preview; removal is a recommendation only. Missing CLI, failed listing, unresolved ticket or unreadable status means unknown, not an empty scan. Finish with every try-it preview classified or explicitly unknown.

6. **Repo extras.** For each main checkout in scope, if `<repo>/.agents/orient.md` exists, read it and run its read-only checks (for example an external request queue that feeds the repo's tickets). The one write an extras file may allow is filing capture-only tickets (`$TICKETS new`) for external items with no local ticket; it never allows status changes, closes or other writes. On docket, use `--body` per `tickets` → Docket approval parts; if the source lacks enough detail, report the gaps instead of filing. Report what each extras file found and every ticket it filed. A failed extras read is unknown, not empty.

## Partial reads

If Herdr or the ticket CLI is unavailable, continue independent reads: git, report files, ready-ticket discovery and previews where available. Report each failure with its scope and a suggested next check; never launch or repair anything to complete the assessment. Neither an unavailable app nor a failed terminal read establishes that no builds are running.

## Answer

Use these short sections; no raw JSON or full backlog dump:

- **Live state:** observation time, core/app availability and gaps. Per repo list coordinator addresses by scope: repo or top-level epic ID and title. Follow `parent` from approved work; mark initiatives without a live coordinator “covered by repo coordinator” if present.
- **Parked** (if any): one line of repo names. Exclude them from all other sections.
- **Needs you (N / unknown):** ticket and terminal, what each needs, evidence and age when known.
- **Issue chats:** ticket → address and any stale or unknown status.
- **In flight:** ticket → terminal/parent → app location, native state/status and report/review progress; or **No builds running** when established above.
- **Frontier:** repo → epic groups and counts, a few candidate IDs, and slot grants (switched) or `pickup` for every approved queue entry (unswitched); distinguish in-flight exclusions and incomplete scans.
- **Unpushed:** repo/branch ahead counts, unknowns, cached-ref caveat.
- **Stale previews:** try-it units and reasons, or none/unknown from the fresh scan.
- **Repo extras** (only when an extras file exists): its findings and the tickets it filed.
- **Next:** one recommended action with a reason. Prefer unblocking a human decision or closing out a report before another build; otherwise pick ready work with its dependency payoff.

Done when every section has fresh evidence or an explicit unknown, and the answer ends with one recommendation rather than taking action. This is a current assessment, not `handoff`'s summary of the preceding conversation.
