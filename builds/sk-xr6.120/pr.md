## Summary

When an approved pull request's regate fails a check on a clean trial merge, the coordinator can send the build a fix round with the gate log as findings. Before, `launch.py round` refused with "inspect docket stalled (in_review)" (sk-xr6.120).

```
launch.py
+ failed_trial_gate(): last gate check since the last stage move failed in merge-approval|integrate,
                       evidence = this build's gate-fail-N.log (exists), head = 2-parent merge whose
                       first parent is the PR head, and gates.json gone
  check_round_pickup(): in_review is allowed only then; every other in_review round is refused as before
closeout.md  the failed-regate step: findings citing the log → round → publish → fresh Approve
```

## Evidence

- Red test first: round exited 2 with `cannot resume pickup in_review`. Green: the brief cites the failure log, the live terminal gets it, the head stays put and no PR operation runs.
- Refused cases: a good receipt, no regate check, a later passing gate, and an ordinary gate failure on the PR head. A refused round leaves loop.md and the brief untouched.
- All eight repo gates pass (`builds/sk-xr6.120/gates.json`).

## Merge Danger

**Door:** two-way. One extra admitted case.

**Blast Radius:** `launch.py round` for in-review tickets in every repo that uses dispatch. Approval, regate and publish are unchanged, and a changed head still needs a fresh Approve. Docket's coordinator reported the case (docket-n0r.6, PR 631).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
