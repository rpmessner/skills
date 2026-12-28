## Summary

A visible build whose design step is skipped by project settings now publishes. Before, launch accepted it and publish refused it before the gates with 'design label and TICKET QUESTION PROPOSAL OPTION must agree' (sk-04s.19, found by foreman's fm-0v5.38 build).

```
launch.py design_skip(ticket, loop=None)
  launch: docket's live rule (unchanged)
+ publish: the recorded `skipped` design event in this build's stage log (not a retired build's)
closeout.py
+ publication_design: skipped=[ticket] when recorded and no explicit pick line
+ push / post_pull_request: the same skipped on their approval rechecks
+ a.visible = picture approval OR design skip → review/try-it routing and `publish visible`
```

## Evidence

- Red first: the design-labelled ticket launched, then publish exited 2 with the 'must agree' refusal.
- Five publish CLI tests pass:
  - it reaches the gates;
  - it's refused with no recorded skip, or with a retired build's skip, even when live settings say skip;
  - review is still required when it applies;
  - try-it is entered when it applies;
  - the PR opens when review and try-it are both skipped by settings.
- All eight repo gates pass (`builds/sk-04s.19/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** publish for visible builds whose design step settings skip, in every repo. Before, they couldn't publish. Builds with a design pick, and non-visible builds, take the same path as before. Only the launch's recorded decision grants the skip: neither the report nor live settings can. It edits `closeout.py`, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
