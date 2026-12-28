## Summary

Regression tests for two slot-grant cases from docket-nwi.66's grant-lapse study (sk-xr6.123). The launcher already handles both correctly, so no production code changes.

```
test_launch.py
  test_design_round_requires_design_grant: a 'new' grant → refused (exit 2, no ask, no redeem, no terminal);
                                           a design_round grant → redeemed and started
  test_sol_step_up_stays_on_sol_while_astra_is_limited: asks for and redeems fix_round, stays on Sol, keeps the old report
```

## Evidence

- Both tests pass on the unchanged launcher. Each failed against a copy of the launcher with its guard removed: the design-grant check removed returned 0, and step-up kept despite the Astra limit asked for `step_up`.
- Five focused launcher tests pass, including ordinary `new` redemption and the stale `step_up` grant case.
- All eight repo gates pass (`builds/sk-xr6.123/gates.json`).
- The wrong `new` grant is issued by docket (skills can't ask for `design_round`), so that issue went to docket's coordinator.

## Merge Danger

**Door:** two-way. Tests only.

**Blast Radius:** none at runtime.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
