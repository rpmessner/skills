---
id: sk-4v2.3
title: "Stop committing pictures with build records"
type: feature
status: closed
priority: 2
parent: sk-4v2
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged PR 384: pictures under builds/ are unmanaged in sync-main, so records PRs leave them out."
stage: "end"
---

## For you
Pictures stay viewable from tickets and pull requests, without growing every copy of the repository.

## Why now
Pictures are 112 of the 125 MB of build records committed in docket, and git keeps every one forever. More were added on 2026-12-23.

## Touches
- What publishing does with pictures in a build folder: they go to the pr-assets branch and are linked
- A check that stops new ones entering the main history

## Leaves alone
- Pictures already in history
- Pictures that are part of the product, such as icons and test images
- Repositories set to keep design pictures local

## How to check
Publish a build that has a picture: the pull request shows it, and the commit on the work branch does not contain it.

## Risk or cost
The pr-assets branch is as public as its repository, the same as today. Pictures that must stay private stay local.

## Visual change
No

## Details
- [ ] Finds why pictures are still published with change documents, and covers that path
- [ ] A failed upload says so and does not fall back to committing the picture
- [ ] Links name a full commit, so they keep working

Agreed in docket-q-491c792d846b3215. Measured in the docket checkout on 2026-12-25.

## Notes
- 2026-12-25 docket: Backlog: Deferred by request
