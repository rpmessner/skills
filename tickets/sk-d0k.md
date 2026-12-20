---
id: sk-d0k
title: "Pin the hc version and run a live Herdr contract check after upgrades"
type: task
status: open
priority: 1
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-19
closed: null
close_reason: null
stage: "build"
---

## For you
Dispatch (and later the runner) pins the Herdr core version it was tested with and runs a short live contract check after every Herdr upgrade: start a terminal with labels, send, read, wait, find it by label, end it. A Herdr change that breaks how builds launch or are found is caught at upgrade, not mid-build.

## Why now
Owner picked this from the landscape survey (sk-q-cacf382fabb91896, item 2; notes/2026-12-19-research-agent-stack-landscape.md). Gas City reports Herdr 0.7–0.8 changed its CLI twice without failing its tests, and two sessions in one space crossed identities.

## Touches
skills dispatch (the pinned version and a contract check script), coordinator start (refuse or warn on an untested hc version), and the dotfiles or install step that upgrades Herdr.

## Leaves alone
Herdr itself; how builds use hc otherwise.

## How to check
With the pinned version, the contract check passes in under a minute and leaves no terminals behind. With a different hc version, coordinator start says which version is untested and how to run the check. Breaking one hc call in a fake makes the check fail naming it.

## Risk or cost
Small.

## Visual change
No

## Notes
- 2026-12-19 docket: Backlog: Created without an approved epic
