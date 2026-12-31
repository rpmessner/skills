---
id: sk-86a
title: "Show ticket titles next to ticket IDs in the tickets and orient skills"
type: chore
status: open
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-31
closed: null
close_reason: null
provenance: {"raised_by":"owner","source_kind":"owner_chat","source_ref":"t10nk","raised_at":"2026-12-31T16:28:16Z"}
---

## For you
Agents following the `tickets` and `orient` skills always give a ticket's title with its ID. You asked for this in the agy chat (t10nk) on 2026-12-31, because the ID alone means nothing to you.

The edits already exist, uncommitted, in the skills main checkout. This ticket puts them in a pull request on top of the current `origin/main`.

## How to check
- `python3 scripts/check.py` and the script tests pass.
- The pull request changes only `skills/orient/SKILL.md` and `skills/tickets/SKILL.md`, plus a pinned description total if the check needs it.
- The new wording from sk-1mh (Owner chat takes over the last coordinator jobs) in both files is still there.
- `/orient` lists every ticket as ID and title.

## Visual change
No

## Notes
- 2026-12-31 user: [instruction ea16b0ea6ef4] Skills coordinator (t109p): the uncommitted edits to skills/orient/SKILL.md and skills/tickets/SKILL.md are the owner's. They asked agy (t10nk) for them at 11:28 on 2026-12-31: "can we update your skills/context you start w/ about foreman tickets to always refer to a tickets' title when you mention the ticket number". Put just those two files in a pull request from a worktree on current origin/main. orient merges cleanly; tickets conflicts on the "docket ready lists cards" paragraph: keep the origin/main text and add only the new title sentence. Leave .claude/settings.json and the ticket and build files out. Do not discard the main-checkout copies until the pull request holds both edits. Merging still needs the owner's Approve.
- 2026-12-31 user: [instruction ea16b0ea6ef4 acting] making the PR from a worktree on origin/main with the two files
