# Review: sk-78y at 7040181

## Standards
- Thirteen commits, one per ported change, each naming its fork commit. Each port has an adapted test, red first.
- Node tests for walkthrough and design-pack are added as a ninth gate.

## Spec
- Every fork commit in the brief is ported or partly ported with a reason (688ca99f: this repo's brief template differs, so only the three savings items moved). The two owner-decided commits (f9c73787, 9be3f54d) are taken per sk-q-ebf8807bcaa8b34c. The do-not-take list is respected.
- A Claude Code build starts with `--autocompact 150000`.
- The `flow` skill no longer names the five dropped skills; the fork had missed one reference.

## Privacy
- `git diff origin/main...HEAD` and the commit messages contain no work names, employer or work paths; I checked them myself.
- The build's own report named work terms in its grep pattern. I redacted that before it can reach a records PR.

## Risk
- `--autocompact 150000` can lose detail in a long build. Compare a few builds, as the ticket says.
- `closeout.py` publish now waits up to 30 s for GitHub to show the pushed head.
- The always-on budget drops by about 370 tokens.
- The Mermaid check needs a Mermaid bundle (`--mermaid` / `MERMAID_JS`) and a Playwright browser; without them it says what's missing.

Result: pass.

## Round note (coordinator, dbecf2c)
- Publish gates failed on main's `test_round_model_starts_claude_on_a_gone_pi_build` (sk-xr6.97), which checked `argv[5] == "--session-id"`. This branch puts `--autocompact` there. The test now asserts `--session-id` follows the harness flags. The round-model and autocompact tests pass. Pass.

## Round note (coordinator, 284590e)
- PR 371 conflicted with main in `factory/workers/builder/worker.md`. This branch adds the Savings list, and main (sk-nrc) adds the second-copy rule, at the same spot. Kept both bullets. Pass.
