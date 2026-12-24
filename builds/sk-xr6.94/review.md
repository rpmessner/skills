# Review: sk-xr6.94

## Round 1 (at ab8d1d0)
- **Important (Spec/Risk):** `model_fallback.LIMIT` was widened with the Claude Code phrases, which changed how Pi and agy errors are read. The brief leaves those alone. Sent back.

## Round 2 (at 512774b)
- `LIMIT` is back to its base pattern. `claude_refusal` tests `CLAUDE_LIMIT` or `LIMIT` on the native error, and `CLAUDE_LIMIT` on the last screen lines above the editor.
- New test: a Pi or agy error reading "You've hit your session limit" is not a limit. It was red against the widened pattern.
- The limit text comes from the installed bundle's string table, `/usr/lib/claude-code/claude`. The test fixture composes the reset clock and says so.
- `fallback` for a live Claude Code build in `error` records `Usage limit` and `Fallback attempt`, marks `claude:<model>` limited, and names the next model. A non-limit error still says "inspect stopped build".

Result: pass.
