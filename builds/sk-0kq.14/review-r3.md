# Review r3: sk-0kq.14 at a21195bb

- The fallback order matches the owner's correction e7903137f4f1: codex Sol, agy Carbon medium, agy Sonnet medium, Claude Code Sonnet, Pi Anthropic Haiku and Sonnet, then Pi Google Carbon last. `model show` prints it. The models.md "Top tier" paragraph says GPT first, agy mid-tier next, Claude Code, Pi Google last, and top tier only with a logged reason. 0e847247 holds the superseded order and is replaced by a21195bb; the gates ran at a21195bb.
- Out of scope, raised to the owner as a question: the seven runner agents' own model lists in `factory/workers/*/worker.md` (from sk-0kq.12) start on Claude Code Opus 5.5 and fall back to agy models that include Neon high, both top tier. models.md now says they "keep their own list". Whether they should follow the top-tier rule is the owner's call.

Verdict: pass.
