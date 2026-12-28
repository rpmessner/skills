# Review r2: sk-0kq.14 at 651f5056

- models.md now has the owner's top-tier rule (3f31bba81f50): mid-tier or cheaper by default, top tier only when truly needed with a logged reason, covering `--complex` and the round-2 step-up. The capital letter is fixed.
- Google fallback entries moved from Neon to Carbon in Pi and agy. No provider lists tiers. The build's reasoning (Ryan called Carbon "a cheaper Google model" than Neon, and the house docs treat Neon as the top Google model) is sound, but it's an inference. The PR body flags it for the owner. Pi lists `google-ai-ultra/gemini-4-carbon`, and sk-0kq.13's KNOWN_AGY_MODELS has `gemini-4-carbon-medium`.
- All eight gates pass at 651f5056.

Verdict: pass.
