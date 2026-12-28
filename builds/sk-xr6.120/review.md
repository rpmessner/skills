# Review: sk-xr6.120 at 8654875a

## Spec
- `launch.py round --from` now accepts an `in_review` ticket only when all of these hold:
  - the last gate check since the last stage move failed, in merge-approval or integrate;
  - its evidence is this build's `gate-fail-N.log`, and that file exists;
  - its head is a two-parent merge whose first parent is the PR head (the regate trial);
  - `gates.json` is gone.
- Otherwise the round is refused as before. Tests cover a good receipt, no regate check, a later pass and an ordinary gate failure on the PR head.
- The coordinator writes the findings. There's no automatic send and no PR operation. closeout.md says to republish and get a fresh Approve.
- A conflicting regate (no trial commit) keeps its existing path: resolve directly, or a sent-back round.

## Standards
- No findings. The evidence reader is separate from the pickup decision. No new stage or transition. closeout.py is untouched, as the brief asked.

## Risk
- Only round admission changes. Approval and publication don't. The merge-approval verifier passes.
- Minor: `folder.relative_to(Path.cwd())` raises outside the main checkout rather than returning False. Launch already runs from the main checkout, so this isn't a finding.

Verdict: pass. Small.
