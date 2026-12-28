# Review: sk-0kq.20 at b6433ae9

## Standards
- No findings. The change stays inside `check_provider`'s Pi branch and uses the standard library's `difflib`. The walrus is fine on Python 3.9. The two closeout fixtures now list the models their scenarios use.

## Spec
- No findings. Pi's provider and model columns must match exactly. A miss names the closest listed models; the real probe suggested `openai-codex/gpt-6-luna` for the typo. If pi can't run, it warns and goes on as before. Unqualified names, codex, agy and fallback are unchanged. The header row is excluded by its `provider model context` columns.

## Risk
- Low. A Pi model missing from pi's list now refuses at launch where it used to start and fail later. A provider whose list pi can't read still goes on. The installed pi's first two columns proved the pair with a real probe.

Verdict: pass.
