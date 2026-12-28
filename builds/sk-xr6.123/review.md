# Review: sk-xr6.123 at 4ad047f3

## Spec
- Test-only, as agreed. Both cases already behave correctly on main.
  - A prepared design round given a `new` grant refuses it (exit 2, no ask, no redeem, no terminal), and redeems `design_round` once capacity lists one.
  - A Sol build at step-up with Astra limited and a prior report asks for and redeems `fix_round`, stays on Sol and keeps the old report.
- Each new assertion failed against a launcher with its guard removed (checked in a disposable copy).
- The wrong `new` grant is issued by docket. skills can't ask for `design_round` (`slot ask` takes only fix_round|resume|step_up|after_pick). Routed to docket's coordinator.

## Standards, Risk
- No findings. Existing CLI fakes. No runtime change.

Verdict: pass. Small.
