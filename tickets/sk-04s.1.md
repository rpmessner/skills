---
id: sk-04s.1
title: "Protect the code that decides approvals"
type: feature
status: in_progress
priority: 2
parent: sk-04s
blocked_by: ["sk-cmw"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: null
close_reason: null
stage: "review"
---

## For you
A change to the code that decides approvals always waits for your Approve, whatever a project's settings say.

## Why now
Once each project can be loosened, an agent could otherwise change the approval code in a loosened project without you.

## Touches
- The shared list of protected files: docket's verdict and rules, close-out, the stage log and the hook list
- The runner, rebuilt in the same change so it does not stop

## Leaves alone
- Each project's own extra protected folders
- Projects without any of these files

## How to check
Open a test pull request that touches one of these files under a Personal project. Docket says it waits for your Approve.

## Risk or cost
Any change to this list stops the runner from starting builds until it is rebuilt, so both happen together.

## Visual change
No

## Details
Decisions 44 and its guards note. Waits for sk-cmw, which edits the same list.

- [ ] Each named file is matched on both sides of a rename
- [ ] No tracked project's recorded answers change
- [ ] The runner starts a build after the change

Spec: docket `docs/specs/project-settings.md`. Design pack: docket `docs/specs/project-settings.design.md`. Both approved in docket-q-b9f60f3566fe6a31; this breakdown in docket-q-8d5e012a7f6c8fcb.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
