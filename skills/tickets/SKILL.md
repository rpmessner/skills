---
name: tickets
description: Use for tickets, doc paths, docket questions, steps, board scheduling, capacity or stages.
---

<!-- house: own -->

# Tickets

## Ticket tool

Choose in the repo that owns the tickets or documents, not necessarily the code repo.

- **`docket.toml` present:** set `TICKETS=docket`. Read `docket --skill` for owner questions (`docket question new` and `wait`) and general CLI guidance. For dispatch reads by project mode, see `orient` → **Frontier**. For stages, see `docket stage --help`.
- **Only `tickets/`:** use the fallback below until approved docket adoption.
- **Neither:** untracked. Stop unless the owner approves onboarding.

In switched projects (`tickets/.board-cutover.json` exists in the main checkout), `docket ready` lists cards saved in Ready by the owner, not slot grants. Elsewhere `$TICKETS ready` lists unblocked work, not approval. Inspect warnings and run `$TICKETS check` after edits. The coordinator creates tickets in the main checkout and closes them after verification and any authorized commit. Builders report new work and send questions to the coordinator (`dispatch`), who raises them with the owner and waits for an answer.

### Epic-first filing

Before filing, check open epics with `docket ls --type epic --status open --json`. Use a fitting open epic and pass `--parent <epic-id>`.
If no epic fits and the request produces several tickets, create the epic first (`docket new … --type epic`), then file its children.
File standalone only for a one-off fix or work that neither splits into several tickets nor fits a current epic.

### Docket approval parts

File every ticket, even chores and epic children, with `docket new "$title" --body "$proposal"` (see `docket new --help`). Write a specific answer below each exact heading in order, before any `## Notes`:

```markdown
## For you
## Why now
## Touches
## Leaves alone
## How to check
## Risk or cost
## Visual change
```

Under `## Visual change` write **one word only**, without punctuation or explanation:
- `Yes` for visible changes including interface copy. Include `design` in `--labels`.
- `No` otherwise. Omit `design`.

The coordinator may batch small chores in one area into one ticket and PR if the batch stays under about 100 changed lines outside tests and doesn't change shared script behavior for other repos. List each chore under `## Touches`.

Describe visible changes under `## Touches`. Put supporting material under `## Details` after the answers, before Notes.

For a bug about how the product looks, set `## Visual change` and capture the defect when possible. Repeat `--picture REF` on `docket new` in viewing order; a path in prose is not an attachment. If no capture is ready, file the bug and run `docket attach ID --picture REF` later. In local mode, use a relative PNG in the host checkout's git-ignored evidence; never upload it. In pr-assets mode, use a same-project PNG URL pinned to a full commit.

`update` and `reopen` require the same parts. Before `docket update "$id" --body "$proposal"`, read `docket show "$id"`. Preserve `## Pictures`, Notes and existing labels: `--body` and `--labels` replace rather than append. On refusal fix every named gap together before retrying.

### Onboard a repo to docket

Never migrate as part of another task. Get Ryan’s approval first, by docket question in a configured repo or in chat. Then, in the target repo’s **main checkout**:

1. Run `docket init` for a new repo, or `docket init --adopt` for `tickets/` without `docket.toml`. Skip this step if `docket.toml` exists.
2. Run `docket check`. Stop if it fails.
3. Run `docket repo request`. Only Ryan adds the repo from the docket window. Never edit his config.

See `docket --skill` → Onboard a repo.

### Owner asks (docket)

If an owner-ask command warns on stderr that the repo isn’t in Ryan’s config, the record won’t reach him. Request the repo as above or ask in chat.

One ask, one record. In the main checkout, both owner chat and the coordinator file questions and steps through `ask.py` (bare `docket step create` stays blocked outside a coordinator). `reused` means the same ask or an open pull request already counts; a different open question or step is refused — withdraw it (`docket question|step withdraw <id>`) and file one ask covering both. Never add another or an owner hold. In the title and question, step or owner hold, say what to open, do and expect in plain words, without ticket shorthand. Name the Herdr space and tab, never the terminal address.

- Decision: `python3 ~/.agents/skills/dispatch/scripts/ask.py question app-1 --kind choice --title 'Backup schedule' --ask 'How often should backups run?' --option Daily --option Weekly --recommend Daily`. For yes/no use `--kind confirm` without options; for open-ended or multi-question rounds (including on a project spec ticket), use `--kind text`.
- Inbox: for an answer to Ryan’s question or a finding to read later, file `docket message new --from <name> --ticket <id> [--asked '<his exact question>'] --title '<subject>' --body '<text>'`. Include `--asked` for answers. Link an existing message instead of copying it. Never use messages for decisions or required actions; nothing waits on them. Builds report to the coordinator instead.
- Something only Ryan can do, try or run (for example, running `/tight-spec` on a spec ticket): never leave it as chat text only; from the asking Herdr terminal use `python3 ~/.agents/skills/dispatch/scripts/ask.py step <id> '<instruction>' --then 'Resume <id>: <next action>'`. Use one line per field. With `--copy` or any `--run`, always add `--machine <name>` (for example `--machine work_mac`). For this machine, add `--copy '<command or path>'` when applicable. If `--machine` names another machine, Ryan has no shared clipboard. Instead, give each `--action` one `--run` he can type (at most 60 characters, no pipes or chains) and an `--expect`. Verify each command runs a script, task or make target already tracked in that checkout. If any is missing or unverified, withhold the whole step; ticket missing commands first and wait until they're available there. Keep paths from this machine out of notes and evidence. Ask for yes/no or a short typed `--report`.
- PR approval: use the Pull requests screen (see Boundaries). If the repo isn’t listed, request the repo. Never file a merge question; docket refuses it.

On `[docket step <id>] done` or `cannot do`, read `docket step show <id> --json`. If done, independently check the result where possible before resuming the ticket in `then`. If the check fails, stop. For `cannot_do`, read `reason` and replan.

- **Switched projects:** record a coordinator wait with `docket column wait <id> --reason '<public reason>'`. Link an open question, step or dependency with `--waits-on <id>` when relevant. Verify the wait has ended, then run `docket column clear <id>`.
- **Unswitched projects:** use `docket hold <id> --reason '<text>'` for approved work waiting on a fact. For just a fact from Ryan with no open pull request, question or step, add `--waits-on owner`. He sees the reason as an action: write his instruction, not a note to yourself. Beside an existing ask, use only `--waits-on <question-id|step-id>`. For a ticket dependency add `--waits-on <ticket-id>`. A hold ends on `docket release <id>`, a linked owner step’s outcome or settled closure, not merely a queue refresh.

### Research results (docket)

A `wayfinder:research` ticket is finished with `docket review report <id> --note <path>…` (notes relative to the main checkout), not `docket close`. Docket refuses the close and any follow-up (`--discovered-from`, gap questions, briefs for its children) until the owner accepts in the window. Accept closes it. Follow-up tickets cite note sections as `note#section`; no `derived_from` or `cites` keys.

### Fallback: `tickets/` without `docket.toml`

Set `TICKETS=foreman`. Use only offline ticket and document verbs (`foreman ready`, `show`, `ls`, `tree`, `new`, `update`, `note`, `dep`, `close`, `reopen`, `check`, `doc path`). Never run foreman service verbs or start its units. Ask the owner in chat.

For legacy repos, check `~/.config/foreman/foreman.toml` or `foreman.local.toml` for merge policy. Generated machine docs live in `docs/machines/<name>.md`. `foreman adopt` is only for explicitly approved, one-way beads conversion in the main checkout, not docket onboarding.

## Documents

Use the Ticket tool rule above. Get document paths from `$TICKETS doc path`; do not invent a location. The layout is:

| Path | Holds |
| --- | --- |
| `docs/*.md` | Long-lived repo documents |
| `docs/specs/<slug>.md`, `<slug>.design.md`, `<slug>/` | Project spec, design pack, mockups and audits |
| `docs/adr/NNNN-<slug>.md` | Architecture decisions |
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

- A coordinator may push a named feature branch (`git push -u origin <branch>:<branch>`, destination spelled out; create branches with `--no-track`) and open a PR; main and master are never pushed. Send Ryan the PR link and wait. Verify docket’s approval for the current head before merging ([Dispatch → Finish](../dispatch/SKILL.md#finish)). Chat and question answers never authorize a merge. Build sessions never push.
