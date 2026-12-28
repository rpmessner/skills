---
id: sk-6r4.2
title: "A pull request with only documents runs only the document checks"
type: feature
status: closed
priority: 2
parent: sk-6r4
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Merged in PR 420: document-only pull requests run only document checks"
stage: "end"
---

## For you
Research notes and ticket records merge after a short check, not the full test run.

## Why now
On 27 December three research notes (docket pull requests 637, 638 and 639) changed no code, and each was set to run all of docket's tests before merging.

## Touches
- Which checks `gate`, `publish` and `regate` run for a document-only change
- Each project's list of document checks

## Leaves alone
- Any change that touches code, scripts, settings or test fixtures: those run every check
- Your approval

## How to check
A pull request with only a research note merges after a check of a minute or two. Add one code line and the full run is back.

## Risk or cost
Low to medium. If a test reads a document, skipping it could hide a break, so a project names which paths count as documents.

## Visual change
No

## Details
closeout.md's merge order already mentions "a docs-only regate with a single cheap gate", but regate reruns the recorded full gates. On 27 December a docket run took about 14 minutes of work, and 36 with its wait for a turn.

- [ ] Each project declares its document paths and its document checks; with no declaration, everything runs
- [ ] Paths that tests read are not documents
- [ ] The choice is made from the diff against the current base, not from what the build says
- [ ] The receipt says that only document checks ran

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
