---
id: sk-zss.2
title: "Dispatch follows project type: prototyping skips review; notice after a typed merge"
type: task
status: open
priority: 2
parent: sk-zss
blocked_by: ["docket-bzn","dot-hfs","sk-zss.1"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-19
closed: null
close_reason: null
---

## For you
Dispatch follows the project type: prototyping builds skip the review stage, and after any merge without your Approve, close-out leaves an Inbox notice ("Merged by the personal rule", link, head, how to revert). One real personal-project build merges on its own, and one production build still waits for your Approve.

## Why now
Merge-types spec (sk-zss; docs/specs/merge-types.md decisions 3, 4, 12; pack Flows). Blocked by sk-zss child 1, docket's typed verdict and dotfiles' guard change (cross-repo, noted).

## Touches
The factory's stage flow for prototyping (review skipped by the type table), dispatch publish and integrate (merge when docket says a typed reason), close-out (the Inbox notice).

## Leaves alone
Production flow; the window.

## How to check
Unit tests: prototyping's stage path skips review; close-out writes one notice per typed merge and none for owner_approved. Live: a form-engine build (personal) merges with no Approve and its notice appears in the Inbox; a skills build still waits for Approve; a personal pull request touching .factory/ waits for Approve.

## Risk or cost
Medium.

## Visual change
No
