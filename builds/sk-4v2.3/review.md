# Review: sk-4v2.3 at 7596f1b

## Spec
- **Cause:** `sync-main.managed()` excluded only `builds/<t>/evidence/`. Docket keeps pictures in `builds/<t>/design/` (363), `captures/`, `shots/` and others, so those rode every records PR: 569 PNGs, about 113 MB.
- **Fix:** `managed()` treats `.png/.jpg/.jpeg/.gif/.webp` anywhere under `builds/` as unmanaged, and `.gitignore` matches. Tests were red first.
- PR pictures still upload to `pr-assets` through the manifest, and a failed upload refuses. Private pictures stay out of the manifest. History is untouched, and tracked pictures stay tracked.

## Local design pictures
- Docket shows a linked project's design pictures from disk: `local_evidence.rs` reads `builds/<t>/design/*.png` paths from the ticket checkout. Not committing them keeps them viewable on this machine.
- A new design picture is no longer on another machine, such as the work Mac. That's the intended trade for a linked project, and it's named in Merge Danger.

## Risk
- `sync-main` now refuses a local picture that collides with one on the work branch, the same as `evidence/` today. Only docket's history has such files.

Result: pass.
