# Review: sk-04s.6 at 430aa9f

## Spec
- `require_approval` adds `settings_allowed` to the allowed reasons only for `approved <ticket>` whose loop.md has `- Rule copy: saved|existing`. It also requires `approved: true`, the head equal to the pinned and live head, the exact key set, and `approved_at` null.
- Everything else still needs Approve: `approved --pull` (no build record means no `rule_copy`), `hand-over`, `queue`, `none:`/`unavailable:` lines, unknown or miscased reasons, and older heads.
- The four checklist cases are tested. The accept case was red first; the refusal cases were already refused, so they now guard against regressions.
- **Model:** the verify-merge-approval world gains `settings_allowed` and `rule_copy`. Its check passes, and all 35 mutants are caught, including 5 new ones.
- **Dotfiles merge guard:** already accepts `settings_allowed` and refuses an owner time, so no change is needed.

## Standards and risk
- Small and table-driven, extending `allowed` and the reason map.
- `loop.md` can be written by a build, but docket only answers `settings_allowed` for a saved copy (decision 38). Close-out's check is a second barrier, not the only one.
- A settings merge posts no Inbox merge notice like typed merges do. I'm leaving it until the owner asks.
- `closeout.py` is a protected path, so this PR waits for Approve.

Result: pass.
