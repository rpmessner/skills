# Review: sk-xr6.119 at 63ff6274

## Spec
- `push_pictures` retries once, and only when `git push --porcelain` reports the pr-assets ref `[rejected] (fetch first)` or `(non-fast-forward)`. It rebuilds the commit on the new remote tip from the same reviewed blobs (`picture_commit` re-reads the tip) and returns the pin that landed. A second rejection, a hook rejection or any other failure raises.
- `design-images` prints the landed pin. `publish` re-renders the Evidence picture table at the landed pin (`render_picture_body`) and rechecks the posted body before pushing the product branch. That covers both callers, as asked.

## Standards
- No findings. The state is a small explicit table (`PICTURE_PUSH_TRANSITIONS`) and error classification is separate. Pushes don't force.

## Risk
- A lost race can't overwrite the competing tip: an ordinary push and a rebuild from that tip. The tests use a real bare remote advanced just before the push, through both commands, with mutation checks. A live GitHub race wasn't run.

Verdict: pass. Small.
