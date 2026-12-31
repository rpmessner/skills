---
id: sk-04s.22
title: "Skills follow the board as docket's only flow"
type: chore
status: closed
priority: 2
parent: sk-04s
blocked_by: ["docket-uba.7"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-29
closed: 2026-12-30
close_reason: "Merged as skills PR 439 (b8f51f56) at the approved head 54271757; full checks passed there. Skills now describe the board only: no ready --go, hold, release, parking or board-cutover check. It merged ahead of the agreed order (dot-p3r and the guard declaration are not in yet); docket is not installed."
---

## For you
When docket makes the board its only flow, the skills stop mentioning Go, holds and parked projects. Coordinators and chats follow the board alone.

## Why now
docket-uba.7 moves every project to the board on install, with no owner command, and deletes Go, pause, hold, First and project parking. Skills still describes two modes (switched and unswitched, added in PR 434) and the Go, hold and parked paths. The docket coordinator (t109m) will send the list of old commands and their replacements when uba.7's build reports.

## Touches
- `skills/dispatch/scripts/coordinator-start` and its test: one frontier prompt (`docket ready` and `docket capacity`) instead of the board-or-Go choice.
- `skills/orient/SKILL.md`: drop the unswitched branch, `ready --go`, `hold --list` and the parked-repo filtering, if docket removes parking.
- `skills/tickets/SKILL.md`, `dispatch/chat.md`, `issue-chat.md`, `global.md`: drop the unswitched wording, the owner-request flag and Go, if docket removes them.

## Leaves alone
- docket. Mentions of "park" or "Go" that aren't about docket (statechart tests, security-audit).

## How to check
Nothing in skills names `ready --go`, `docket hold`, `docket release`, `docket go`, project parking or `tickets/.board-cutover.json` as a choice. `run_tests.py -s skills/dispatch/scripts` and `scripts/check.py` pass.

## Risk or cost
Small, but timing matters: merge after uba.7 merges, close to its install. The two-mode wording keeps working until then.

## Visual change
No

## Notes
- 2026-12-30 user: Caller check against docket-uba.7 Consumer handoff (2026-12-30, skills main 79cf5291): BREAKS (tells agents to run a removed command):
1. skills/dispatch/scripts/coordinator-start:18-20 and :389. FRONTIER_PROMPT says "else docket ready --go --json", and scoped starts rewrite it to "ready --go --scope". test_coordinator_start.py:205-212 and :921 assert that text.
2. skills/orient/SKILL.md:59 (Unswitched: docket ready --go, pickup, unclaimed) and :96 (pickup for unswitched); :33 and :53 (source: parked, filter parked checkouts).
3. skills/tickets/SKILL.md:76: "Unswitched projects: use docket hold <id> --reason …". Replace it with column wait and column clear.
LIKELY BREAKS (needs dotfiles):
4. pi/house-guard/test.ts:137 expects "docket ui send go demo-1" and "ui send ungo demo-1" to be blocked. The guard runs ~/.claude/hooks/docket-owner.py, which reads owner_ui_send from docket guard paths. In v5 that is [answer], so both cases would turn into allows and the test fails, unless dotfiles' hook keeps go/ungo in its list. I couldn't run it against v5: the only uba.7 binaries in /var/tmp are from Dec 13 and have no contract verb. Tell me which way dotfiles goes. Its fallback list at docket-owner.py:119 also still has go and ungo.
STALE WORDING (no command runs, but it describes the two modes):
5. skills/tickets/SKILL.md:18, skills/dispatch/chat.md:9 and issue-chat.md all key on tickets/.board-cutover.json. Does that file still exist after the v5 first-load migration? If it doesn't, the "switched" test becomes false everywhere.
6. skills/dispatch/global.md:9: the parked-repo routing.
Unaffected: no use of pause, resume, first, triage, park or unpark, column preview or column switch, or --owner-request outside the lines above. Closed tickets, questions and steps under tickets/, questions/ and steps/ are history and stay as they are.
Merge order: the skills change should merge just before or with the docket install, because the current wording still works on v4.
- 2026-12-30 user: 2026-12-30 t109m: item 4 is not a break. Dotfiles' guard always adds its built-in minimum (which lists go and ungo) to the live answer, so house-guard test.ts:137 still passes under v5. If dot-p3r trims go/ungo, change test.ts with it, agreed with t109j. Item 5, whether tickets/.board-cutover.json persists after migration: asked of uba.7, answer pending.
- 2026-12-30 user: 2026-12-30 t109j: dot-p3r keeps go and ungo in docket-owner.py's minimum owner_ui_send, so house-guard test.ts:137 needs no change. Item 4 is settled.
- 2026-12-30 user: 2026-12-30 t109m: under v5, tickets/.board-cutover.json stays in every main checkout as a committed migration record, not a switch. Drop every check on that file (tickets SKILL.md:18, chat.md:9, issue-chat.md, orient, coordinator-start) and describe the board only. All open questions are settled; the scope is the list above minus item 4.
- 2026-12-30 user: 2026-12-30 t109m: docket-uba.7 is up for Approve as docket#717 (head 874f19f9). Install order: #717, dot-p3r, the guard declaration, sk-04s.22, then install. docket stays uninstalled until sk-04s.22 merges.
- 2026-12-30 user: [instruction 15c2bff7cd9a] PR 439 (head 54271757) is built and the owner approved it at 19:49 EST, but foreman cannot merge it: its branch is named feat/sk-04s-22-..., and docket needs sk-04s.22 in the name to match the run. Do not merge it yet. Agreed order: dot-p3r, then the guard declaration, then this PR, then the docket install. Once the first two are in, the skills coordinator merges PR 439 through the normal guard and does its close-out, coordinating with t109g so the foreman run ends without the ticket being offered again. Do not rebuild it, rename the branch or open a second pull request.
- 2026-12-30 user: [instruction 15c2bff7cd9a acting] PR 439 open at 54271757; holding the merge until dot-p3r and the guard declaration are in; asked t109j and t109g
- 2026-12-30 user: 2026-12-31: PR 439 reviewed (7 files, the full scope; no ready --go, docket hold/release/go/park or board-cutover left in skills/). Waiting for dot-p3r and the guard declaration (dotfiles t109j; dot-p3r not started, owner deciding whether to build it by hand since foreman expects main). After the merge, leave foreman terminals t10m3 and t10m4 and worktree skills-worktrees/sk-04s-22-b9df70b0b84d5829 alone until t109g gives the step to end the run.
- 2026-12-30 user: 2026-12-31 t109g, clean end of the foreman run (confirmed with t109m): 1) merge PR 439 through the guard; 2) docket close sk-04s.22, before anything else; 3) tell t109g, who has t10m3 run foreman abort (fallback: docket connect end sk-04s.22 --reason … from the skills main checkout once the terminals stop); 4) docket question ls, and withdraw the run's merge question if it is still open; 5) then remove worktree skills-worktrees/sk-04s-22-b9df70b0b84d5829 and its branch. Still waiting for dot-p3r and the guard declaration before step 1.
- 2026-12-30 user: [instruction 15c2bff7cd9a done] PR 439 merged 01:27Z as b8f51f56 at approved head 54271757 (not by the skills coordinator, ahead of dot-p3r); sk-04s.22 closed; foreman run end handed to t109g
