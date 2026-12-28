## Summary

Builds wait once for their final checks, with a timeout sized for the whole run, instead of waking every three minutes (sk-c63). Each wake is a model turn that rereads the whole session. On 27 December, 79 Pi builds made 1,027 waits totalling 44 hours, mostly on the 180-second default against 14 to 40 minute gate runs.

```
factory/workers/builder/worker.md  (Build loop, one line)
- hc wait <terminal> until it exits
+ one `hc wait <terminal> --timeout <whole run>` per tool call, tool timeout a little longer
+ harness cap shorter than the run → use the cap and report it (Claude Code: 600000 ms → --timeout 590)
+ on `message`: end the call, handle it, then wait again on the same terminal
+ read the gate log after exit, or between waits only after a timeout
```

## Evidence

- Probes with the installed Herdr:
  - child exit ends the wait (`reason: exit`, `exit_code: 17`);
  - a coordinator message sent 8 s into an armed wait ended it at 14.65 s with `reason: message`.
- Pi's Bash ceiling is 2147483.647 s. Claude Code's foreground Bash is documented at 600000 ms; a higher value is accepted without error, but clamping isn't measurable with a short command.
- The build's own final gate took one wait of 28m35s, with no log reads in between.
- All eight repo gates pass (`builds/sk-c63/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** every build's wait on its final gate, in every repo. A build now sits in one long wait. A coordinator message still wakes it at once. Frontmatter is unchanged, so foreman's runner is unaffected. It edits `factory/workers/`, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
