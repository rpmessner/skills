## Summary

The coordinator now merges first the work that unblocks other tickets, instead of running publishes and regates in arrival order. On 2026-12-25 PR 382 and sk-04s.2 blocked docket-n0r.3 and seven docket tickets behind it. They waited behind runs that unblocked nothing, with only 1 of 15 slots building, until docket-chat's instruction 56375b6797f3 reordered them by hand.

```diff
 dispatch/closeout.md  step 6
+ **Merge order:** one full test pass at a time, so choose what runs next:
+   already gated → docs-only regate → most-unblocking heavy run (other repos count) →
+   approved merges before publishes awaiting Approve → arrival order; a peer coordinator's reorder wins
```

Tickets: sk-xr6.109

## Evidence

- **Gate:** `python3 scripts/check.py` passes.

## Merge Danger

**Door:** two-way

**Blast Radius:** coordinator guidance only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
