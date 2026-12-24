# Review: sk-xr6.98 at a146fb2

## Standards
- A one-line widening in the renamed `inherited_finishing_grant`, plus the message printing the grant's real job. The test follows the sk-xr6.97 grant test.
- Nit, accepted: `require_grant(ticket, grant['job'], grant)` now checks only expiry. It's correct, because the job was already matched in the helper.

## Spec
- A fix round with a live `resume` grant redeems it (red: `slot granted to resume, not fix_round`). `step_up` still works, and other pairs refuse; the test now uses `after_pick`. `models.md` names both jobs.

## Risk
- Only fix rounds whose ticket holds a `step_up` or `resume` grant are affected. It uses the same one slot. Docket is unchanged.

Result: pass.
