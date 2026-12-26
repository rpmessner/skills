## Summary

Publish no longer checks screenshot captures. The reviewer and you still see every picture in the PR. The dispatch audit you accepted found these checks needed their own fixes (sk-xr6.69, sk-xr6.81 twice, sk-pif). You chose to delete them on 2026-12-24 (sk-q-e282f24dcfeade86).

```diff
 closeout.py
-  check_captures, capture_sections, check_capture_head, require_capture_ancestor, is_ancestor,
-  capture_neutral, recapture_message; their calls in check_publish, documents() and push()
-  push(): "captured evidence needs the current base"
   posted_body: Captured: line now names the published head directly (docket still requires it)
   kept: publication_design, template_lines, capture_*_lines, check_owner_names (design-images and pictures use them)
 closeout.md
-  the capture ancestry, path and base-move refusals
```

Tickets: sk-gmv.5

## Evidence

- `rg` finds no remaining caller of a deleted name.
- `test_closeout`: 371 tests pass. The first run's 9 failures came from removing `template_lines`, which is now kept.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Publish in every dispatch repo stops refusing on stale or unrelated captures.
- Merge approval, gates, review evidence, `design-images` and docket's posted-body check are unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
