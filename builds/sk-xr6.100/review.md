# Review: sk-xr6.100 at 253917f (coordinator self build)

## Standards
- One paragraph in `go-queue.md` → Slots. It replaces the existing "never launch-failed" line rather than adding a second place.

## Spec
- Names `docket slot withdraw <ticket> <job>` for an unneeded finishing ask that is still waiting, or granted but unredeemed, matching docket-nwi.53's `--help`.
- Keeps "never `launch-failed`" for this case.
- For a redeemed ask: `launch-failed` is for a launch that cannot start, and `slot release` is for a self build.
- No dispatch file said to hold a ticket only to drop a grant (`rg` for "no longer need", "unneeded", "unused grant"), so there was nothing else to change.

## Risk
- Docs only. Needs docket at or past docket-nwi.53 (installed here; the Mac session waits on its own install).

Result: pass.
