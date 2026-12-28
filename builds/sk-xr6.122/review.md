# Review: sk-xr6.122 at b91c568a

## Spec
- **Important: the takeover fallback fails against the real docket.** `withdraw_hidden_slot_ask` treats a refusal as "no ask" only when `stderr.strip()` equals `error: <t> has no matching finishing slot ask to withdraw.` exactly. The installed docket prints that line, then `Usage: docket slot withdraw …` and `Try: docket slot withdraw --help` (checked: `docket slot withdraw sk-04s.9 after_pick` → rc 2 with all three lines). So for a taken-over build with no hidden ask, the first job's refusal raises and close-out fails, which is the common case. Fix: match the first stderr line (or check that the no-match line is present) with rc 2, keep raising on any other refusal, and make the test fake print docket's real three-line stderr.
- Otherwise the spec is met. Withdrawing on first publish after review and after a takeover fix, keeping a still-needed same-head round, and retrying after an unrecorded push are all right. The closeout.md takeover line is fine.

## Standards
- No other findings.

## Risk
- After the fix, the fallback still depends on docket's wording. Note it in a code comment naming the docket command, so a wording change shows up as a clear failure.

Verdict: send back (one Important).
