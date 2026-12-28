## Summary

A build launched without `--model` starts on the tier Jev judged its ticket needs, mapped onto GPT: haiku → Luna, sonnet → Sol, opus → Astra, with Jev's pick logged as the top-tier reason. With no confident score, launches behave as today (sk-0kq.18; owner answer to sk-q-7175432b0227cd8c).

```
launch.py
+ jev_model(ticket): docket capacity --json → scores[ticket]
    override with a reason, or Jev score with confidence ≥ 0.55 and jev_model → (model, reason)
    anything else → None (factory default)
  prepare: no --model/--complex/--self → jev pick via available_model (limits still fall back)
           loop.md: Model policy: jev · Model reason: "Jev picked opus (confidence 0.74, jev_model …)"
  start: first start uses the recorded pick
models.md  the mapping
test_docket_contract  scores is an optional read
```

## Evidence

- Launch tests:
  - haiku → Luna, sonnet → Sol, opus → Astra (with a logged reason);
  - confidence below 0.55, no `scores`, bad JSON or a failing docket → the default;
  - a docket override with a reason wins;
  - `--model` and `--complex` win;
  - a limited pick falls back.
- The score shape was checked against docket's live `capacity --json`. On 2026-12-26 the owner opted skills into Jev (`[jev] projects` now lists `"sk"`), so skills tickets get scores from their next Go.
- All eight repo gates pass at 368de11b (`builds/sk-0kq.18/gates.json`).
- Known gap: `restart` of a Jev build picks the factory default instead of the recorded pick. Restart applies only to untouched builds.

## Merge Danger

**Door:** two-way.

**Blast Radius:** every unpinned build launch in every repo makes one more `docket capacity` read (10 s timeout; failure means the default). Only tickets with a Jev score change model. The Haiku-to-Luna, Sonnet-to-Sol and Opus-to-Astra mapping is a judgment you can adjust in `launch.py`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
