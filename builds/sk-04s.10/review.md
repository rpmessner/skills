# Review: sk-04s.10 at 366c4146 (base 69924057)

## Spec
- Publish rechecks a risky review skip with `docket repo rules --pull` once the PR exists, sends the build back to review and stops. `approved` refuses at the pinned head until review is recorded there. A `never` skip or no skip never asks docket. Only review is skippable in skills today, so covering review meets "the skipped stage". No findings.

## Standards
- `review_applies_at_pull` fails closed on every bad answer, including an unknown version. Heredoc test edits are disclosed and harmless.

## Risk
- Merge path: verify-merge-approval check passes; mutants 37/37, including two new ones for the risky recheck. The world.py `text=True` fix is to the model only.
- Follow-ups for the coordinator: `stage_rules` doesn't check docket's version (file a skills ticket); the dotfiles merge-approval hook doesn't recheck a risky skip (tell the dotfiles coordinator).

Verdict: pass.
