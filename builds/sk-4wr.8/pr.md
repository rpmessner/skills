## Summary

Preparation for the trial day of the chat and coordinator pair. No script changes.

```diff
 skills/dispatch/
+├── trial.md     # the day's checklist: five checks, each with what you do, what you should see,
+│                # the evidence the coordinator records, and an empty Result line
 └── chat.md      # one new rule: "What did X find?" → read X's inbox, cite the message id and title, never copy it
```

The five checks in `trial.md`:

1. You get an answer from chat while a publish gate is running.
2. "Stop that build" reaches the right build and the push that follows is refused.
3. The coordinator is closed and restarted mid-day; every instruction and ask still exists once, with its original id.
4. Chat is closed and a build's question still reaches you as a docket question.
5. A pi session started as chat is made to continue by the turn-end check when it ends on an unrecorded question.

It also lists two things that are not built, to watch for: no reservation before a pull request is posted, and no timer for a missed wake.

## Evidence

- **Before:** asked "the owner asks what the docket coordinator found yesterday; what do you do?", 0 of 5 fresh sessions reading `chat.md` went to the inbox.
  **After:** 5 of 5 ran `docket message ls` then `docket message show <id>`, cited id and title, and copied nothing.
- Every command in `trial.md` was checked against its `--help` or run in a scratch repository with temporary home folders (`docket message new/ls/show`, `docket question ls`, `docket step list --all`, `instruct.py pending/status`, both `coordinator-start` forms).
- `python3 scripts/check.py`: 68 skills, 0 errors. `python3 -m unittest discover -s skills/dispatch/scripts`: 353 tests pass.

**Not verified:** the day itself. `trial.md` is a plan; none of its five checks has been run with a real pair.

## Merge Danger

**Door:** two-way

**Blast Radius:** small

`trial.md` is loaded by no skill. The `chat.md` line is read only by a session started as owner chat.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
