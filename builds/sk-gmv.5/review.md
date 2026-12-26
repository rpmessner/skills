# Review: sk-gmv.5 at 2d83d64

## Standards
- Deletions: 8 lines in, 333 out. The one changed line in `posted_body` keeps the `Captured:` line naming the published head, which docket still requires.

## Spec
- **Deleted:** `check_captures`, `capture_sections`, `check_capture_head`, `require_capture_ancestor`, `is_ancestor`, `capture_neutral` and `recapture_message`, with their call sites in publish, `documents()` and `push()`, their tests and the `closeout.md` refusal text.
- **Kept, with reasons** (the brief allowed keeping a helper with another use):
  - `publication_design` decides where the body goes and its pending state;
  - `template_lines` skips fenced examples (removing it broke three tests);
  - the `capture_*_lines` and `check_owner_names` helpers serve `prepare_pictures`, `design-images` and `file-design-question.py`.
- **Decision on `push()`'s refusal** ("captured evidence needs the current base"): it was part of capture freshness, so removing it matches the owner's choice to drop capture checks, and the reviewer and owner still see every picture. Accepted. No restore.
- `rg` finds no callers left. `test_closeout`: 371 tests OK.

## Risk
- A stale picture can now reach a PR; that's the stated trade-off. Merge approval, gates, review evidence and docket's posted-body check are untouched.

Result: pass.
