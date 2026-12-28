## Summary

Each slot grant leaves a trail in docket: when the coordinator's wake read it, and each launch attempt or refusal on it. So before anyone changes the ten-minute grant expiry, you can see why grants lapse (sk-xr6.121, from docket-nwi.66's study of 22 lapsed grants).

```
docket_contract.py  + SlotNotices: best-effort `docket slot notice <grant> --result <r>`
                      (silent no-op on older docket without the command; one warning per run otherwise)
go-state.py --grants  + record `read` once per returned grant
launch.py  + LaunchPermit.observe_grant: `launch-attempted` once a known read finds the matching live grant
           + on exit without redeeming (any refusal, preflight or docket): `launch-refused`
           ~ fresh_slot_job(): same new/design_round/after_pick choice, computed once
```

## Evidence

- Red first: the read, refusal-then-retry and provider-refusal tests found no events.
- 11 focused CLI tests:
  - no read on background, failed or scoped-out reads;
  - silent on older docket;
  - one warning on a real error;
  - refusal then retry;
  - exact job matching;
  - no added capacity reads.
- Against a candidate docket built from docket's main in a scratch folder, with the installed docket untouched: grant 42 showed `read, read, launch-attempted, launch-refused, launch-attempted` in `capacity report --json`, and grant 43, never read, had none.
- All eight repo gates pass (`builds/sk-xr6.121/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** every coordinator wake and every slot launch in every repo makes up to a few extra `docket slot notice` calls, each with a 5 s timeout. The installed docket doesn't have the command yet, so nothing is recorded until it does. Notices never grant, use or return a slot. A launch that fails before the launcher knows its grant isn't recorded; docket-nwi.70 (a read-only grant lookup) would close that gap.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
