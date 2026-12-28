# Review: sk-xr6.121 at 85daf790

## Standards
- No Critical or Important findings. One optional-command adapter (`docket_contract.SlotNotices`) owns the notice call, the unknown-command check (one place for sk-vew to switch to codes) and a single warning per run. Observations hang off the existing `LaunchPermit` and don't add admission states.
- I checked the job refactor. `fresh_slot_job` picks `design_round` when `design == [DESIGN_ROUND]`, else `after_pick` when `after_pick()` holds, else `new`. That matches the old branch: `mockups` in `start` is `design == [DESIGN_ROUND]` (launch.py:2454), and the old code checked `after_pick` only when not mockups. The round job is computed the same way as before, just earlier. Admission order is unchanged.

## Spec
- `read` is recorded once per returned grant per `go-state --grants`, after scope filtering, and not for background or failed reads. `launch-attempted` is recorded once when an existing read finds a matching live grant. `launch-refused` is recorded on any exit after that without redeeming, including preflight refusals, per the boundary I set. A successful redeem never records a refusal.
- No new capacity reads, and the expiry is unchanged. Docket owns the routing results (delivered, refused and so on), which the report says.
- The gap (failures before the launcher knows a grant) is documented and points to docket-nwi.70.

## Risk
- Records only. Notices don't grant, consume or return slots. The installed docket lacks `slot notice`; its unknown-command reply makes recording a silent no-op after the first try, so wakes and launches are unaffected. Each notice has a 5 s timeout. The candidate docket probe showed grant 42's events in order, and grant 43 (never read) had none.

Verdict: pass.
