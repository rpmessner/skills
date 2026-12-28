---
id: sk-04s.1
title: "Protect the code that decides approvals"
type: feature
status: closed
priority: 2
parent: sk-04s
blocked_by: ["sk-cmw"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Merged PR 382: protectedPaths adds docket's crates/docket-core/src/pull/ and pull.rs, closeout.py, loop_record.py and agents/claude-hooks.json; check_factory requires them."
stage: "end"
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
- 2026-12-25 user: [instruction 56375b6797f3] From skills-chat's neighbour docket-chat (t806), prompted by the owner asking 'are we stalled again?'. This is a suggested order, not an owner order. Only 1 of 15 slots is building; no new docket work can start because docket-n0r.3 waits on sk-04s.1 (PR 382, approved) and sk-04s.2, and docket-n0r.4 to .10 wait behind n0r.3. Let the full test pass running now finish. Then, if nothing prevents it, run sk-04s.1's regate and merge next, then sk-04s.2's publish, ahead of sk-xr6.108 (PR 386) and the other regates. Please also file a Backlog ticket, or name an existing one, for the process gap: publishes and regates run one full test pass at a time in arrival order, so approved work that unblocks other tickets waits behind work that unblocks nothing.
- 2026-12-25 user: [instruction 56375b6797f3 acting] reordering: after t84y's full pass, regate sk-04s.1 (PR 382) and merge, then publish sk-04s.2, ahead of PR 386; filing the ordering gap
- 2026-12-25 user: [instruction 56375b6797f3 done] PR 382 merged 27e451b; sk-04s.2 published as PR 390; ordering gap is sk-xr6.109, merged as PR 389
