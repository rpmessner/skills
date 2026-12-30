Build commits `5cc95dd8`, `27e5778e`, and `971a235d` on `chore/sk-04s.20-board-queue`. Start, resume, and orient distinguish the saved Ready queue from capacity grants in switched projects; unswitched projects still read Go. Scoped coordinators scope either queue. The guides distinguish board waits and scheduling from legacy holds and Go.

Verified: `python3 scripts/check.py` (0 errors), `python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts` (124 passed), `docket check` (valid, existing ticket warnings), and `git diff --check`. The launch prompt tests failed before the fix and passed after it. No screenshots; prompts and agent guidance only.

The installed CLI initially documented only `column preview`. By the final check it exposed `switch`, `wait`, and `clear`, although `ready --help` still described Go. An isolated scratch fixture confirmed the installed CLI reads a saved Ready card, returns a `.granted` array, and cycles the card through `column wait` and `column clear`. The legacy fixture found the Go-approved ticket. No real project was switched, no live coordinator was started, and no live grant was redeemed.

To try: start a coordinator with this launcher on a test project whose mode is known. On a board project with a saved Ready card, look for that card and the separate capacity grants in its report. On an unswitched project, look for the approved Go queue. Use the launch tests if neither project has a safe test coordinator.

Cutover follow-up: `skills/dispatch/scripts/ask.py` is outside this ticket's queue/prompt scope and still unconditionally reads `docket hold --list --json`. The board fixture confirmed Docket refuses it, so the helper cannot file questions or steps after cutover as written. Update that path before switching Skills. The installed `docket --skill` also still gives legacy Go guidance.

Round 2: Dispatch now points directly to `tickets` → **Owner asks** for waits. Owner chat again says only the owner sets Go in unswitched projects, matching issue chat. Rechecked both lines against their references; `git diff --check`, `scripts/check.py`, and all 124 dispatch tests passed again. `ask.py` was left unchanged for the follow-up.

Round 3: Reproduced `2106 != 2104` in `scripts/test_check.py:108`. Updated the expected legacy description total to `2106`; the actual budget and its limit are unchanged. `python3 skills/dispatch/scripts/run_tests.py -s scripts` passed all 17 tests, and `python3 scripts/check.py` reported zero errors.
