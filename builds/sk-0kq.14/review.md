# Review: sk-0kq.14 at 03fb9740 (base a30f996b)

## Spec
- The builder is Pi `openai-codex/gpt-6.2-sol`. The fallback list is in the owner's order, with the agy Claude pool as Sonnet medium only (agy lists no GPT model, a coordinator decision). `model show` on the branch prints them. Tests walk each entry limited in turn across harnesses, and check each model is listed by its own harness. The live Codex CLI edit check is left for the first real Codex CLI build (noted on the ticket).

## Standards
- Minor: "allowed Pi builders; The builder default…" has a capital after a semicolon in models.md.

## Risk
- The test fixture pins the old builder so launch tests don't track config. Fine.

Verdict: pass, plus one round for the owner's instruction 3f31bba81f50: put the top-tier rule in models.md and check no fallback entry is a top tier. Fix the Minor in the same round.
