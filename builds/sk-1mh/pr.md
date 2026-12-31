## Summary

The owner chat now does the last record jobs itself, so no repo coordinator needs to run for them.

```diff
 owner chat, on an explicit owner request
-  record an instruction, hand it to the coordinator
+  close a dropped ticket
+  stop a Foreman build (stop instruction + wait), resume it
+  save ticket records through a records PR
+  restart a dead Foreman
+  Backlog: say it cannot, point at docket's board
   never approve or merge code
```

`chat.md` holds the rules. The chat's launch prompt, `orient` and `tickets` no longer send these jobs to a coordinator. Legacy coordinator builds keep the old handoff.

## Try it

With no repo coordinator, ask an owner chat to close a disposable idle ticket, stop a disposable Foreman build, and approve a PR. Expect a close with its reason, a stopped run with its card waiting, and a refusal. Asking for Backlog should get "I can't, move the card on the board".

## Evidence

- **Before:** the chat's launch prompt said "Never ... record or clear waits, publish, merge, retire or close".
  **After:** 86 `test_coordinator_start` tests pass and `scripts/check.py` reports 0 errors.
- Scratch docket repo: `docket close` and the stop and resume instruction transitions work from a non-coordinator terminal. `docket update --status backlog` refuses.

Not verified: no live owner chat ran these jobs, and no Foreman stop, resume, restart or records PR was exercised.

Two docket follow-ups, not filed: a chat cannot move a card to Backlog, and docket's own owner-chat prompt (`owner_chat.rs`) still says never close work.

## Merge Danger

**Door:** two-way

**Blast Radius:** owner-chat

A chat may now change ticket records and stop builds when asked.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
