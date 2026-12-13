---
id: sk-d3m
title: "One command starts a repo's coordinator, and the skills say what each docket wake-up line means"
type: feature
status: open
priority: 1
parent: sk-nda
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-13
closed: null
close_reason: null
stage: "Waiting on owner: try a real launch"
---

## Context
From the docket coordinator (t1), after the owner's questions on 2026-12-13: 'what is the correct way to launch a new coordinator?' and 'I'm not going to manually edit a toml file every time'. He opened a new agent session in a repo whose coordinator had ended; docket still named the dead address, so five go marks reached nobody and the new session sat at an empty prompt.

docket's side is docket-dnc.40: docket finds a repo's coordinator from live Herdr terminals (label role=coordinator, or the single unlabelled agent session in the main checkout), sends it one catch-up '[docket] ready: <ids>' line, and shows in the window when nobody is reachable. No config edit.

## What to build
1. One command (or skill step) that starts a coordinator for a repo: a Herdr terminal in the repo's main checkout, named after the repo, labelled role=coordinator, with the agent started on an opening instruction to run orient and then act on the go queue. It refuses or reuses when a live coordinator for that repo already exists.
2. The skills (dispatch 'Wake-ups', read by orient) state what a coordinator does on each line docket sends, so a fresh session needs no handoff note:
   - '[docket] ready: <ids>' (one or several ids)
   - '[docket question <id>] answered ...' and 'reopened'
   - '[docket] <repo> #<n> merged'
   Today dispatch covers the first and third in one paragraph; the question lines and the multi-id form are not described.

## Open points for the spec
- Where the command lives: a script in the dispatch skill, an hc template (none exist today: 'hc templates' is empty), or a docket verb that calls Herdr. House rule: glue between Herdr and docket lives in the skills.
- Which agent and model a coordinator starts with, and whether the owner picks per repo.
- What happens to a standing handoff (handoffs/<coordinator>.md) when a coordinator is replaced.

## Acceptance
- [ ] The owner runs one command in a repo with no coordinator and gets a labelled, named coordinator terminal that orients and reports without further input
- [ ] With go marks already set before launch, the new coordinator picks them up (docket-dnc.40's catch-up line, or its own first read of the go queue)
- [ ] Running the command again while that coordinator is live starts no second one
- [ ] A fresh agent given only the skills and each of the three line kinds reads state and acts correctly (tested with fresh sessions, not asserted)
- [ ] scripts/check.py passes within the always-on budget

## Notes
- 2026-12-13 user: Owner accepted the six defaults in question sk-q-22acb866e8ad6ad0 (2026-12-13); they replace the open points for the spec.
- 2026-12-13 user: Merged in pull request 31 (e1b5fc4). Open: the owner tries a real launch (skills/dispatch/scripts/coordinator-start --focus . in a docket repo with no coordinator); the ~/.local/bin link awaits his yes; no fresh-agent run of the wake-up table yet.
- 2026-12-13 user: Status reset to open by the coordinator: the build is merged and its terminal removed; nothing is left to build. Stage set to show it waits on the owner's try.
