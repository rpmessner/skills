## Summary

Builds run a project's own commands from docket's settings: before the pull request opens and after the merge, each with a time limit, recording how each went. A failing before-PR step stops publish before anything is pushed. A failing after-merge step keeps the merge and leaves the ticket open (sk-04s.5).

```
launch.py   rule copy → custom-steps.json beside loop.md, written once; a round keeps it
            loop.md: - Custom steps: saved N | unreadable (<reason>)
closeout.py publish: gates → before_pull_request steps → push → PR
            install: install → after_merge steps
            each step: sh -ec in its own process group; past its limit → group killed, failure
            failure → builds/<t>/gate-fail-N.log + steps-<point>.json; error names the step and log
            require_custom_steps: refuse 'unreadable', or 'saved' with the file missing or unreadable
```

The steps a build started with are the ones it runs. A command changed in docket later only reaches builds launched after the change. Builds launched before this feature have no `Custom steps` line and run no steps, as they do today.

## Evidence

- Tests:
  - a failing before-PR step stops publish with no PR;
  - a passing step runs before the PR;
  - a step past its time limit fails at both points;
  - a failing after-merge step keeps the merge and leaves the ticket open;
  - an unreadable rule copy is recorded at launch and refused at publish and install;
  - pre-feature loops publish and install without steps;
  - a round keeps the steps it started with.
- All eight repo gates pass at c79172b3 (`builds/sk-04s.5/gates.json`).
- Follow-up filed: sk-04s.13 (spec decision 38, the stricter of the saved steps and current settings at merge).

## Merge Danger

**Door:** two-way. With no steps in settings, close-out is unchanged. No project follows settings yet.

**Blast Radius:** `closeout.py publish` and `install` for every repo, and `launch.py`'s prepare and round. Step logs reuse the `gate-fail-N.log` name, so sync-main's ignore and clearing cover them. A slow step is capped by its own time limit.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
