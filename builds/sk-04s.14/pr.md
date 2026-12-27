## Summary

Close-out reads project settings only from the docket answer version it understands. Any other version counts as no answer, so review runs as it did before settings (sk-04s.14, from sk-04s.10's review).

```
launch.py stage_rules(ticket)
  verdict = json.loads(docket repo rules --json)
+ not a dict, or version is not int 1 → None   (caller: older routing, review runs)
  answer = verdict['answer'] …
```

## Evidence

- New test: docket answers version 2 with review set to never. Before the change, publish skipped review. After it, review is required.
- Real docket today answers `"version": 1`, so routing is unchanged.
- All eight repo gates pass at f75ff289 (`builds/sk-04s.14/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** the settings reader for publish in every repo. Only an unknown future docket format behaves differently: review runs instead of being skipped.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
