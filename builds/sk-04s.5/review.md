# Review: sk-04s.5 at 6e33e602 (base 06ffe736)

Coordinator review of the full diff (5 files, +218 −14).

## Standards
- Follows the existing plan and effect pattern in closeout.py. The step runner uses a process group and kills it on timeout. No findings.

## Spec
- Important: fails open when the build has a rule copy whose steps can't be read. `copy_custom_steps` returns None for an unreadable file or a non-list `custom_steps`. `keep_custom_steps` then saves nothing, and close-out runs no project steps without saying so. A project that follows settings could publish without its required before-PR steps. Fix: when the loop's `Rule copy:` line is `saved` or `existing`, a missing or unreadable `custom-steps.json` makes publish refuse, naming the file. Launch records it in loop.md as `Custom steps: unreadable (...)` rather than skipping silently. A build without a saved or existing copy (projects not on settings) stays unchanged.
- Minor: no test for an after-merge timeout. Add one.
- Out of scope, filed separately: decision 38 (stricter of the saved copy and current settings at merge).

## Risk
- After-merge failures surface only through exit status and `steps-after_merge.json`. Acceptable for this ticket, since retire doesn't run and the ticket stays open.

Verdict: send back for the Important item.
