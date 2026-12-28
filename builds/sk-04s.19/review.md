# Review: sk-04s.19 at bb06d21b

## Standards
- No Critical or Important findings.
- Minor, left as is: `design_skip` now has two modes, docket's live rule at launch and the recorded `skipped` event at publish, selected by `loop=`. Two small functions would read more plainly, but both modes are short and documented.

## Spec
- Publish reads the skip once from this build's stage log (the `skipped` design event with docket's evidence, stopping at a retired build's `end`). All three approval checks use it: admission, before push and before opening the PR. An explicit pick line still goes through full approval.
- `a.visible` (pick or design skip) now drives review/try-it routing and the `publish visible` step, so a design-skipped visible build keeps its visible routing. `a.marked` still drives the picture body.
- Red first: launch accepted the ticket and publish refused it with 'must agree'. Five CLI tests pass:
  - publish reaches the gates;
  - refused with no skip, or with a retired build's skip;
  - review still required when it applies;
  - try-it entered when it applies;
  - PR opened when review and try-it are both skipped.

## Risk
- Live settings and the build's report can't grant a publish skip; only the recorded launch decision can, as tested. Builds without a skip are unchanged.

Verdict: pass.
