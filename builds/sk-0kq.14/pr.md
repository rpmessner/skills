## Summary

New builds start on Pi `openai-codex/gpt-6.2-sol` instead of Haiku on the paid API, which is out of credit. The automatic fallback list adds the Codex CLI and agy, so nobody picks them by hand. `models.md` gains the owner's top-tier rule (sk-0kq.14; owner answer sk-q-2660861815867eea and instructions 3f31bba81f50, d824976a8b1f and e7903137f4f1).

```
factory/workers/builder/worker.md   builder: pi anthropic/claude-haiku-5-5 → openai-codex/gpt-6.2-sol
factory/factory.yaml x-house.models.fallback (in order):
  codex gpt-6.2-sol · agy gemini-4-carbon-medium · agy claude-sonnet-5-5-medium
  · claude claude-sonnet-5-5 · pi anthropic/claude-haiku-5-5 · pi anthropic/claude-sonnet-5-5
  · pi google-ai-ultra/gemini-4-carbon (last)
  (Opus off the list; it stays the complex-slice model)
skills/dispatch/models.md   new order and default; Top tier paragraph (GPT first, agy mid-tier next,
                            Claude Code, Pi Google last; top tier only with a logged reason)
```

**Three choices for you to check:**
- **agy Claude pool:** agy lists no GPT model on this host, so the "agy Claude and GPT pool" entry is agy Claude Sonnet 5.5 medium alone.
- **Google tier:** no provider labels tiers, so Neon was judged the top Google tier and Carbon was used instead. Evidence: you called Carbon "a cheaper Google model" than Neon, and the house docs treat Neon as the top Google model. If Neon isn't top, the Google entries can go back to Neon.
- **Pi Google last:** you said the credits running down are Pi's Google use and agy's allowance is still full, so agy stays second and Pi Google is last.

## Evidence

- `launch.py model show` prints Pi Sol as the default and the fallback list in the order above.
- Tests mark each fallback entry limited in turn, and the next launch picks the following one across Pi, agy, the Codex CLI and Claude Code. Every model is listed by its own harness.
- On 2026-12-26 the coordinator checked Codex Sol, agy Gemini (Neon and Carbon) and Google AI Ultra with a one-word prompt, then cleared their stale limit marks.
- All eight repo gates pass at a21195bb (`builds/sk-0kq.14/gates.json`).
- Not yet run: the first real Codex CLI build's first edits (an owner-record edit blocked, an ordinary edit allowed). The coordinator checks it on the first Codex CLI build.

## Merge Danger

**Door:** two-way; config and docs.

**Blast Radius:** every new build launch in every repo. Running and prepared builds keep their model. Pi Sol and Codex CLI Sol share one Codex quota, so one limit can stop both. Changing `factory.yaml` pauses foreman's runner until its pin is updated; the foreman coordinator gets the merge commit.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
