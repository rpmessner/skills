---
id: sk-uzq
title: "main red: sk-v2t's step-up tests expect the round prompt from before sk-oc9"
type: bug
status: closed
priority: 0
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: sk-vk9
labels: []
created: 2026-12-19
closed: 2026-12-19
close_reason: "Merged in PR 238: the three step-up tests use self.prompt(brief); dispatch suites 747 OK on both Pythons."
---

## For you
The dispatch suite passes on main again.

## Why now
After PRs 230 (sk-oc9, worker body prepended to prompts) and 233 (sk-v2t) both merged, three sk-v2t tests on main fail: test_sol_build_first_fix_round_stays_on_sol, test_sol_build_second_fix_round_switches_live_build_to_astra, test_sol_step_up_stays_on_sol_while_astra_is_limited. They assert the round prompt is only 'Read <brief> and do what it says.'. sk-vk9's republish found it.

## Touches
skills/dispatch/scripts/test_launch.py: assert self.prompt(brief) as the other tests do.

## Leaves alone
launch.py.

## How to check
The three tests and the dispatch suites pass on both Pythons.

## Risk or cost
None: tests only.

## Visual change
No

## Notes
Also worth knowing: sk-v2t's publish gates passed, so its merge of main may have predated PR 230. File a lesson if publish can pass gates on a stale base.
- 2026-12-19 docket: Backlog: Created without an approved epic
