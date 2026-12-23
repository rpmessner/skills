# Review: sk-xr6.87 (head ca831bf, base 9f532f2; coordinator t5c8, 2026-12-23)

Read: ticket, brief, both reports, both commits (launch.py, models.md, test_launch.py), and docket-1ph.4's loop.md (read-only), the case that prompted the ticket.

## Round 1 (8365e02)
Spec, Important: the stranded-grant recovery needed a `Check launch` startup-failure line. Docket-1ph.4 confirmed startup (`working turn=0`) before Pi hit the credit error, so it has no such line, and `restart` would still have refused. Sent back as round 2.

## Standards
No findings. The recovery reuses `restart` and the existing admission path; no new command.

## Spec
No findings.
- A stuck round skips a limited newest Fable, stays on the recorded model or the first unlimited fallback, says so, and asks for `fix_round`.
- When every model is limited, it uses the existing refusal.
- `restart` reuses an outstanding `step_up` grant for a gone Pi terminal when the round HEAD is unchanged, there's no report, and either startup failed or the round's model is marked limited. One attempt only.
- A test shaped like docket-1ph.4 recovers; the same record without the mark refuses.

## Risk
Minor: the capacity read moved earlier in `start` and is reused, so the grant read and the admission happen in the same call as before. Redemption code is untouched; the step-up tests and the enforced-admission tests pass.

Findings: Standards 0/0/0, Spec 0/1 fixed/0, Risk 0/0/1. Verdict: publish.
