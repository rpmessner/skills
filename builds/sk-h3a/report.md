# sk-h3a build report

Commit `d5e4a617` on `chore/sk-h3a-shared-rules`. The skills say to fix the cause once and file a lesson ticket only if the mistake cost the owner real time or happened again. State machines and formal state diagrams are for complicated flows, not plain statuses, toggles, or short linear flows. Existing machines were untouched.

`python3 scripts/check.py` passed at ~3,547 of 4,200 tokens. `python3 skills/dispatch/scripts/run_tests.py -s scripts` passed all 17 tests after updating the existing description-size expectation. No new checks. `git diff --check` passed.

To review, run `git show d5e4a617` in the build worktree and read the changed guidance against the ticket. No visual change. Verification covered the wording and repo checks above, not fresh agent sessions.
