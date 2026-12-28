## Summary

Complex builds run on Opus 5.5 and stuck reviews on Fable 5.2, both in Claude Code on your Max subscription instead of out-of-credit Anthropic API. Builds skip Claude Code once Max's weekly window is 70% used, so your chats and coordinators keep the rest (sk-0kq.16; you accepted this in sk-q-2660861815867eea, points 3 and 6). It also fixes a `factory.yaml` source slip foreman found.

```
factory.yaml x-house.models
- complexSlice: pi anthropic/claude-opus-5-5        + claude claude-opus-5-5 (fallback Pi Astra)
- stuckReview: pi, newest fable from pi list        + claude claude-fable-5-2 after 3 rounds
+ claudeMaxWeeklyUsedPercent: 70
  x-runner: visible review+try-it-skipped `reported` row  source: agent → world
launch.py
+ BuildModels: per-admission availability; reads `omarchy-agent-usage-claude --limits-only` only when a
  Claude Code candidate is reached; >= 70%, or unreadable/stale/expired → skip Claude Code with the reason
+ stuck round needing a harness change: refuse while the old terminal is live (prints hc kill + rerun),
  then a new Claude session in the same worktree; records Switch harness / Switch model
check_factory.py  + one source per event; threshold validated
model_fallback.py + choose(admit=…); Fable selector from pi's list removed
```

## Evidence

- CLI tests:
  - 69% → Claude Code Opus;
  - 70% → Pi Astra, with the reason and reset time;
  - an unreadable, stale or expired reading skips Claude Code;
  - a stopped Claude build resumes on Astra;
  - a working terminal is left alone, and an idle one gets the exact stop and retry commands;
  - the next round launches Fable without losing the prior commit.
- Red first:
  - the old CLI started Pi Anthropic Opus at 69%;
  - `>=` mutated to `>` started Claude at 70%;
  - the old factory check accepted mixed sources.
- `launch.py model show` prints the complex model, the stuck-review model and the 70% reserve. A real usage read, with no account details: weekly 26%, resets 2026-12-31.
- The factory stage model checked 918 states without faults and 3,456 with one fault, with no rule broken. All eight repo gates pass (`builds/sk-0kq.16/gates.json`).

## Merge Danger

**Door:** two-way. Revert the `x-house.models` lines to go back to Pi.

**Blast Radius:**
- Complex and stuck-review builds in every repo move to Claude Code on Max until the 70% reserve. Ordinary builds are unchanged.
- `factory.yaml` changes, so foreman's runner stops comparing skills builds until its pin moves. The coordinator tells foreman's coordinator at merge.
- It edits `factory/` and the launcher, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
