# Review: sk-04s.4 at 52ec3bb

## Spec
- A new Design line, `Agent picked: TICKET OPTION`, is accepted only when `docket repo rules <ticket> --json` gives `answer.design_pick == "agent"`. Docket core reports `design_pick` only when design applies (`rules/tests.rs` 484–500).
- Any doubt refuses with the usual "owner must pick" error, which asks the owner: no command, a null answer, a failure or bad JSON. The owner setting is unchanged.
- The record is the loop's Design line, with `approved[ticket] = 'agent picked'`. No `design_approved` or question record is written, so nothing reads it as owner approval.
- The pictures are still published on the marked path.

## Discovered work
- The build worried that `docket ready` would keep an agent-pick ticket at `needs_design`. Docket main already has `design_pick_approved` feeding pickup (`slots.rs:709`, `output.rs:734`), so I filed nothing.

## Standards and risk
- Follows `check_approval` and the `docket_query` patterns. 5 tests, red first.
- Close-out uses only `bool(approvals)`.
- Not tried live: the installed docket predates `repo rules`, so today such a line is refused, which is the safe direction.

Result: pass.
