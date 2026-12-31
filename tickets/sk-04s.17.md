---
id: sk-04s.17
title: "An Install replacement step runs once under the project's Install setting"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["docket-n0r.16","sk-04s.12","sk-04s.16"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-30
close_reason: "Dropped by the owner, not delivered (instruction 445abaab8913, Backlog grooming 2026-12-30): it changes workflow scripts that are being deleted, and foreman now does this work."
---

## For you
A project's own Install step replaces the built-in install and runs once, only when the project's Install setting says so (always, only for risky changes, or never). It isn't run as an ordinary after-merge step.

## Why now
docket's coordinator (t805), 2026-12-27, for docket-n0r.8 (custom steps). The install setting comes from docket-n0r.13 (merged; the install row in `repo rules`) and docket-n0r.16.

## Touches
- `closeout.py` install and the after-merge step point: a custom step marked as the install replacement runs in place of the built-in install, under `install_skip`'s rule (sk-04s.12), once.
- Its tests.

## Leaves alone
- Ordinary after-merge steps.
- Projects with no replacement step: the built-in install as today.

## How to check
With a fake docket:
- Install always → the replacement runs once, the built-in install doesn't run, and the replacement doesn't also run as an after-merge step.
- never, or risky with a non-risky change → neither runs, and the skip is logged.
- No replacement → today's behaviour.

## Risk or cost
Medium: the merge path. `closeout.py` is protected under the owner's pause, but this unblocks project settings. Build after sk-04s.12 and the attempts ticket.

## Visual change
No

## Notes
- 2026-12-27 user: Shape agreed with docket-n0r.8's builder (t9c8), 2026-12-27: the settings rule copy gets an optional top-level install_step with the same step fields as a custom step (name, command, limit_seconds; point fixed to after_merge), separate from custom_steps. Timing comes from values.install (always|risky|never) via repo rules' install row. Skills runs it in place of the built-in install, once, and writes its outcome to builds/<t>/steps-install.json with the same {point, steps, earlier_attempts} shape, point "install". It is never scheduled by the generic after_merge loop.
- 2026-12-29 docket: Backlog: Deferred by request
- 2026-12-29 user: Moved to Backlog per owner instruction 347fb87c6806 (sk-q-c1de45b49169500b): the closeout.py code it changes is deleted; it would need rewriting for foreman.
