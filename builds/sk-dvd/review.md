# Review: sk-dvd at ccc2406

## Standards
- Text only, in `wayfinder`, `orient` and one `go-queue.md` sentence. No helper script, because the existing `ask.py step` and `docket step` verbs already enforce one open step per ticket.

## Spec
- A HITL next ticket (grilling, prototype, an owner task) gets one card on the map before it's claimed. A claimed ticket leaves the `docket ready` frontier, which is why the card is filed first.
- Research files none. The card is withdrawn when the ticket closes or a different ticket comes next.
- orient lists a map waiting on the owner with no card under Needs you.
- **Deviation, accepted:** `docket step done` is owner-only, so the owner marks the card done and the session only withdraws. This keeps docket's rule.
- Probed in a scratch repo: file, reuse, refusal of a second card, withdraw, refile.

## Risk
- Docs and skill text only. The orient check and a live map session following the text weren't exercised live; the first real map pick will show them.

Result: pass.
