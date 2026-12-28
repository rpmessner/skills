## Summary

`launch.py` now refuses a Pi `--model` that pi doesn't list, before the build starts, and names the closest listed models. docket-nwi.69 launched on `openai-codex/gpt-6.2-luna`, which doesn't exist, and failed at its first turn (sk-0kq.20, owner instruction 022f92ff7b4c).

```
launch.py check_provider (Pi branch)
- refuse only when pi lists nothing for the provider
+ collect pi's listed models for the provider (skip the header row)
+ refuse a model not in that list:
+   "pi lists no model openai-codex/gpt-6.2-luna; try openai-codex/gpt-6-luna, ..."
  (pi failing to run still warns and goes on; unqualified, codex and agy unchanged)
```

## Evidence

- Red then green: `go --model openai-codex/gpt-6.2-luna` exited 0 and prepared a worktree before the fix. Now it exits 2 before preparing.
- Seven focused launch tests: the four ticket cases, a provider with no models, a model whose columns match the header, and a round that keeps its model.
- Real probe against the installed pi: it accepts `openai-codex/gpt-6-luna` and refuses the typo with the suggestion above. No agent session started.
- All eight repo gates pass (`builds/sk-0kq.20/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** every Pi launch with a provider-qualified `--model`, in every repo. A model pi doesn't list now stops at launch instead of failing at the build's first turn. If pi's list can't be read, launch warns and goes on as before.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
