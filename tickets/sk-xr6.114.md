---
id: sk-xr6.114
title: "Close-out's trial merge builds in /var/tmp by default"
type: task
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-26
close_reason: "Merged in PR 401: close-out trial and records worktrees default to /var/tmp; an explicit TMPDIR wins"
stage: "end"
---

## For you
A publish or regate no longer fills the /tmp RAM disk unless you set TMPDIR. Its trial copy goes under /var/tmp by default.

## Why now
On 2026-12-26 docket's docket-n0r.4 regate built about 17 GB under /tmp (a tmpfs) because `closeout.py`'s trial merge uses `tempfile.TemporaryDirectory()` (line 764) with the default tempdir. That filled /tmp to 72%, which failed skills' go-state tests (sk-xr6.113). Each coordinator works around it by exporting TMPDIR=/var/tmp in its own wrapper; docket's coordinator (t805) suggested the default move into the script.

## Touches
- `skills/dispatch/scripts/closeout.py`: the trial checkout's parent folder; an explicit TMPDIR still wins
- `closeout.md`: drop any advice to set TMPDIR by hand

## Leaves alone
- Small temporary files close-out writes (PR bodies, snapshots)
- Where builds keep their own scratch files

## How to check
With TMPDIR unset, a publish's trial checkout appears under /var/tmp, not /tmp; with TMPDIR set, it follows TMPDIR. A test pins both.

## Risk or cost
Small. A machine with no writable /var/tmp falls back to the default tempdir.

## Visual change
No

## Notes
- 2026-12-26 user: Correction: the trial checkout is created by trial_tree() (closeout.py ~line 2808, tempfile.TemporaryDirectory()), not line 764 (that's the pictures commit). records_tree() (~2709, mkdtemp) is a worktree too and can follow the same default.
