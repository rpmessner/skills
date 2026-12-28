## Summary

Close-out follows a project's install setting. When docket's settings answer turns the install off for a merge (never, or risky-only for a non-risky change), `closeout.py install` skips it and logs `skipped` by settings, instead of running the install. When the owner's Approve is needed was already docket's decision, accepted through sk-04s.6's `settings_allowed` path; tests here confirm it (sk-04s.12, decision 12).

```
closeout.py
+ install_skip(a): saved rule copy AND docket repo rules has an install row
                   AND applies false AND value in (never, risky) → (setting, value)
  install(): skip → log skipped event (skipped=install), no install.json, exit 0
loop_record.py  SKIPPABLE_STAGES += 'install'
factory/workers/writer/worker.md  close-out evidence: skipped install → say so, expect no install.json
```

## Evidence

- Tests with a fake docket:
  - approve risky and install never → a non-risky merge is accepted with a saved rule copy, and the install is skipped and logged;
  - a risky merge waits for Approve;
  - no rule copy → Approve is needed and the install runs;
  - old docket, garbage JSON, a null answer, no install row, or a risky change → the install runs.
- verify-merge-approval and verify-factory-stage-log checks and mutants pass unchanged. Approve-by-settings is already modelled, with mutants, since sk-04s.6.
- All eight repo gates pass at f23c2528 (`builds/sk-04s.12/gates.json`).

## Merge Danger

**Door:** two-way. Every doubt runs the install. It can't fire until docket adds an `install` row to `repo rules`, which the docket coordinator was asked for.

**Blast Radius:** `closeout.py install` for every repo with an install hook, and loop_record's skippable stages. Foreman's coordinator checked: its watcher passes over the event, and its runner will drop `install.json` from the writer's inputs when it's absent (filed at merge). The writer's instructions now cover a skipped install.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
