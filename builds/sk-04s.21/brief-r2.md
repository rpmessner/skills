# sk-04s.21, round 2

Thanks for the finding. Docket already does what `ask.py` does: `docket question new --ticket <id> --one-ask` and `docket step create … --ticket <id> --one-ask` refuse a different open ask and stop when the ticket's pull request is the ask. So this ticket's fix is to delete, which the "Build it into the tool" rule allows:

1. Delete `skills/dispatch/scripts/ask.py` and `test_ask.py`.
2. Change every caller to the native command with `--one-ask`: `skills/dispatch/SKILL.md:18`, `dispatch/chat.md:7-8`, `tickets/SKILL.md:66-70`, `tight-spec/SKILL.md:62-65` and `:167`, `to-tickets/SKILL.md:140`, `wayfinder/SKILL.md:133`. Keep each rewrite short. Check whether docket itself refuses `step create` outside a coordinator (tickets says "bare docket step create stays blocked outside a coordinator"), and word the owner-chat path to match what you find.
3. Before you write each sentence, check the native output fields (`reused`, the refusal) against `--help` or a scratch project that hasn't been switched. Say in the report what you confirmed and what you didn't.

Don't change the dotfiles guard (`~/.claude/hooks`). It checks `docket step create` and `ask.py step` the same way, so the native form is already covered. Its now-dead `ask.py` branch is for the dotfiles coordinator; mention it in your report.

The running sibling sk-04s.20 edits `dispatch/SKILL.md`, `chat.md` and `tickets/SKILL.md` too. Work on your branch as it is, and I'll tell you when to merge origin/main after sk-04s.20 lands.
