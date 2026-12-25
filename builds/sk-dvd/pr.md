## Summary

When a planning map's next ticket needs you live (grilling, a prototype or a task of yours), the map session files one docket card saying which chat tab to open and what to say. orient flags any such map with no card. On 2026-12-24 you had "zero cards for form engine", while fe-b01.4, a grilling ticket, waited only on you.

```diff
 wayfinder
+  Owner step: before claiming a HITL next ticket, file one card on the map (ask.py step <map> '<instruction>' --then '<next>')
+  reuse a card for the same ticket; withdraw one for another ticket, or when the ticket closes; research files none
+  the owner marks the card done (docket step done is owner-only)
 orient
+  Map cards: a map whose first frontier ticket is HITL with no open step -> Needs you
 dispatch/go-queue.md
+  map pickups: the owner card is the map session's (wayfinder -> Owner step)
```

Tickets: sk-dvd

## Evidence

- **Scratch-repo probe of the verbs:**
  - `ask.py step` filed a card on the map ticket.
  - The same instruction reused it, and a different one was refused while a card was open.
  - `docket step withdraw` cleared it, and a new card then filed cleanly.
  - `docket ready` drops a claimed ticket from the frontier, so the card is filed before the claim.
- **Not exercised live:** orient's new check and a real map session following the text.
- **Gates:** `scripts/check.py` (always-on budget unchanged), the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Map sessions file and withdraw one docket step per HITL ticket.
- orient adds a read-only Needs you line.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
