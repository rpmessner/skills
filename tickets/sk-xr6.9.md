---
id: sk-xr6.9
title: "factory: a fix round sent between publish's gates and its pull request is not logged"
type: bug
status: in_progress
priority: 2
parent: sk-xr6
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
A fix round sent after publish's gates pass but before the PR is posted shows in the stage log.

## Why now
verify-factory-stage-log model check (sk-xr6.6), Finding B: the log says publish while the builder is fixing.

## Touches
launch.py FACTORY_STEPS (round at publish) and factory.yaml if it needs an edge. Update known-findings.txt when the lines go GONE.

## Leaves alone
Publish's gate order.

## How to check
check.py reports Finding B lines GONE; dispatch tests pass.

## Risk or cost
Low.

## Visual change
No
