## Summary

After the coordinator accepts a build's report, or takes over its fix, publish withdraws the build's leftover finishing slot ask through `docket slot withdraw`. That ask then can't collect a new grant that lapses (sk-xr6.122, from docket-nwi.66's grant-lapse study: 3 of 22 lapses).

```
closeout.py
- drop_superseded_slot_ask(): docket hold (never removed the ask)
+ settle_publish_holds(): on first publish too, withdraw waiting or granted finishing asks
                          (fix_round, resume, step_up, after_pick) the published head supersedes, then hold as before
+ withdraw_hidden_slot_ask(): after a takeover, capacity hides the ask, so try each finishing job;
                              rc 2 with docket's no-match first line = none; any other refusal fails
+ supersedes_finishing_asks(): a same-head republish keeps a still-needed round; an unrecorded pushed head counts
closeout.md  withdraw right after a takeover, before starting the fix
```

## Evidence

- Red tests first: stale asks stayed after first publish following review, after a takeover fix, and after a republish (the fake stopped letting a hold delete the ask). In round 2, the takeover test failed on docket's real three-line no-match stderr.
- Green: withdrawal after review, after a takeover (hidden ask), after a retry following a refusal, and on republish of a waiting ask or an unused grant. A still-needed same-head round is kept. Another ticket's ask is left alone. A fresh round after withdrawal works. Any other withdraw refusal still fails.
- Probed the installed docket's `slot withdraw` no-match output (rc 2, three lines).
- All eight repo gates pass (`builds/sk-xr6.122/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** publish in every repo that uses dispatch with docket slots: it now withdraws superseded finishing asks instead of only holding them. The takeover fallback depends on docket's no-match wording. A change there fails publish loudly rather than silently.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
