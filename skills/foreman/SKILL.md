---
name: foreman
description: Use for offline repo tickets, document paths, or user-approved foreman adoption.
---

<!-- house: own -->

# Foreman

## Ticket tool

Choose in the repo that owns the tickets or documents, not necessarily the code repo. In examples across skills, set `$TICKETS` to the executable for that repo:

- `docket.toml` present: `TICKETS=docket`.
- `tickets/` but no `docket.toml`: `TICKETS=foreman`.
- Neither: untracked. Stop and ask about adoption (below).

Both use the same offline ticket and document verbs. Never run foreman service verbs or start its units.

## Ticket content (direct CLI)

In a `tickets/` repo, run these commands directly from that checkout.
They read/write local files without a server. `--json` is available throughout. Invalid input fails;
handled I/O failures can warn with exit 0, so inspect the returned ticket and run `$TICKETS check`.

| Operation | Files (`tickets/`) |
| --- | --- |
| Inspect / list / frontier | `$TICKETS show <id> --json` / `$TICKETS ls --json` / `$TICKETS ready --json` |
| Create | `$TICKETS new "<title>" --type <type> --parent <epic> --blocked-by <ids> --body "<text>"` (omit unused flags) |
| Start | `$TICKETS update <id> --status in_progress` |
| Note / edit body | `$TICKETS note <id> "<note>"` / `$TICKETS update <id> --body "<full body>"` |
| Close / reopen | `$TICKETS close <id> --reason "<reason>"` / `$TICKETS reopen <id>` |
| Block / unblock | `$TICKETS dep add <blocked> <blocker>` / `$TICKETS dep rm <blocked> <blocker>` |
| Graph / validate | `$TICKETS tree <id> --json` / `$TICKETS check --json` |

File ready means open, all blockers closed, not an epic; `in_progress` is the claim (no assignee field).
Filter children from JSON by `.parent`; there is no `ready --parent` flag. New ticket ids are allocated
in the main checkout by the coordinator, not by parallel build worktrees. The coordinator also owns
closure after verification and any authorized commit. Build sessions report new work to be filed.

No tracker yet: ask for user-approved `foreman adopt` in the main checkout.
It registers the repo, creates or converts `tickets/`, updates instructions and installs the check hook;
it stops before committing. Don't migrate incidentally or change config to make a command succeed.
Adoption converts beads one-way to ticket files; never migrate incidentally.

## Documents

Use the Ticket tool rule above. Get document paths from `$TICKETS doc path`; do not invent a location. The layout is:

| Path | Holds |
| --- | --- |
| `docs/*.md` | Long-lived repo documents |
| `docs/specs/<slug>.md`, `<slug>.design.md`, `<slug>/` | Project spec, design pack, mockups and audits |
| `docs/adr/NNNN-<slug>.md` | Architecture decisions |
| `docs/machines/<name>.md` | Generated machine docs (foreman only) |
| `builds/<ticket-id>/` | Working documents for a ticket (use the epic id for epic-wide work) |
| `notes/<YYYY-MM-DD>-<kind>-<slug>.md` | Documents not about one ticket |
| `handoffs/<coordinator>.md` | A coordinator's standing handoff |

Slugs are lowercase kebab-case, at most 40 characters. Note kinds: `research`, `diagnostic`,
`audit`, `update`, `message`, `check`, `decision`, `retro`.

Fixed names inside a ticket's build directory:

| Name | Holds |
| --- | --- |
| `brief.md`, `brief-r2.md` … | Builder prompts, including fix rounds |
| `message-r<N>.md` | Follow-up to a running builder (starts at 1) |
| `report.md`, `report-r2.md` … | Builder reports |
| `review.md`, `review-r2.md` … | Reviews |
| `loop.md` | Loop state |
| `pr.md` | PR body |
| `plan.md` | Build plan |
| `evidence/` | Screenshots, verify runs and logs; any names inside |

`$TICKETS doc path <kind> <ticket-id>` prints an absolute path in the **main checkout of the
repo holding the ticket**, never the builder's worktree or code repo. Supported ticket kinds are
`brief`, `message`, `report`, `review`, `loop`, `pr`, `plan`, `evidence`; `--next` selects the next
free round. Brief/report/review round 1 has no suffix; later rounds use `-r<N>`. Resolve the
brief and report with `--next`, check their rounds agree, and give the builder the explicit absolute
report path in the `dispatch` brief. Write to the supplied path, even from another checkout.

For an unticketed note, run `$TICKETS doc path note <kind> <slug>` in the intended repo. The CLI
prints today's path. It does not allocate specs, design packs, ADRs or standing handoffs: use the
table for those, keeping the draft's spec slug and the coordinator's identity. Create needed parent
directories before writing. On a CLI error, read the diagnostic rather than inventing a path.

Text documents are committed by the coordinator with ticket commits. Evidence stays in the main
checkout and is git-ignored (`builds/*/evidence/`). Throwaway scripts and logs belong in the agent's
scratchpad or `/private/tmp`, not this document layout.

On commit, `$TICKETS check` refuses newly added `.md` and `.html` documents outside the layout.
`README.md`, `AGENTS.md`, `CLAUDE.md`, `CHANGELOG.md` anywhere and the repo's `[docs] allow` globs
are exempt. Existing files in `[docs] legacy` folders may be edited, not newly added. Errors name
the file and the `$TICKETS doc path` command for its replacement.

## Boundaries

- Questions, decisions and approvals go to the user in chat. Wait for the answer there.
- A coordinator may push a named feature branch (`git push -u origin <branch>:<branch>`, destination spelled out; create branches with `--no-track`) and open a PR; main and master are never pushed. A PR is merged only after Ryan approves that PR, in docket's Questions screen (a confirm question with the PR URL as evidence; required where the merge-approval rule is on) or in chat; then the coordinator merges it. Build sessions never push.
