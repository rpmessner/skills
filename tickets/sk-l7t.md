---
id: sk-l7t
title: "A short, plain Open Factory Spec factory for the new foreman"
type: task
status: closed
priority: 2
parent: null
blocked_by: []
related: ["sk-biw"]
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-28
close_reason: "Merged in PR 430: factory/factory.yaml is a plain Open Factory Spec 0.2.0 factory (build, then merge) with foreman, builder and reviewer workers; foreman's check reports it valid. x-house.merge-types kept unchanged for docket. No README change for a reader."
---

## For you
The factory file foreman runs is short and follows the plain Open Factory Spec: build, then merge.

## Why now
The new foreman (fm-2hj), which you approved, needs a factory to run. Today's file describes the old fixed route.

## Touches
The `factory/` folder in skills.

## Leaves alone
The two short pages of rules for builders and coordinators, which stay in use until foreman takes over.

## How to check
Foreman's own check accepts the folder with no problems reported.

## Risk or cost
Low. Replacing the old file breaks the old launch scripts, so it lands only after they are deleted.

## Visual change
No

## Details
- [ ] `factory/factory.yaml` for Open Factory Spec 0.2.0 replaces today's file in place; there are never two
- [ ] Stages: build, then merge. A pictures gate for visible changes, and an Approve gate before merging
- [ ] Workers: one foreman, one builder, and a reviewer the foreman uses when a change is risky. The builder's text comes from builds/sk-biw/builder.md
- [ ] No `x-runner` table and no `x-` key that defines the flow. Other worker files go
- [ ] Workers call only `foreman stage`, `foreman ask` and `foreman done` for their run, as in docket's docs/specs/foreman.md once the owner approves it

Waits for the launch-side deletion in sk-biw, because launch.py reads today's file.

## Notes
- 2026-12-27 user: [instruction b1d0bad3eabd] Do not start sk-l7t until the launch side is deleted under sk-biw, because launch.py reads factory/factory.yaml. Foreman's coordinator (t807) uses this ticket as a blocker for its later slices.
- 2026-12-27 user: [instruction b1d0bad3eabd acting] not starting sk-l7t
- 2026-12-27 user: [instruction b1d0bad3eabd done] sk-l7t not started; it waits for sk-biw's launch-side deletion, whose order is in question on sk-biw
- 2026-12-28 user: 2026-12-28 coordinator (instruction 0193c7000cd9 on sk-biw): docket reads the project types and protected paths from factory/factory.yaml. sk-l7t replaces that file, so it must keep that table until docket holds it itself, or merges without Approve stop working.
- 2026-12-28 user: 2026-12-28 coordinator: PR 430 (c7c29f00), reviewed. merge-types kept byte-for-byte; foreman check valid. Needs the owner's Approve (factory/ is protected).
