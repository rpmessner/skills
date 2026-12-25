## Summary

Skills switches to foreman's runner driving its go queue whenever no skills coordinator is running. The runner met its watch-phase bar, and you agreed to count it (fm-q-8af9bc5f1b3dc413). Foreman then asked for this switch (fm-0v5.11, 2026-12-25).

```diff
 .factory/imports/house.yaml
   x-house:
+    runner: drive                       # missing key = watch (factory-runner.md decision 35)
 scripts/check_factory.py
+  x-house.runner: watch | drive accepted; other values refused
 skills/dispatch/scripts/repo_factory.py
+  reads and prints "Runner: drive"
```

Tickets: sk-xr6.104

## Evidence

- **Red, then green:** `test_check.test_repo_factory_file_accepts_runner_mode` failed first with "unknown key 'runner'". `test_repo_factory.test_runner_mode_is_read_and_printed_only_when_set` covers reading, printing and refusing.
- **workers.include needs no change:** `launch.py worker` takes runner workers from the shared `factory.yaml` `x-house.runnerWorkers`. That list already names briefer, reviewer, writer, presenter, answerer, recovery and follow-up. Foreman's `repo_facts.ex` reads only `runner` and `differences`.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way. Removing the key, or starting a skills coordinator, puts skills back to watching.

**Blast Radius:**
- Once this merges and no skills coordinator is live, foreman's runner takes the skills go queue, including builds in flight, which it rebuilds from their loop records.
- You decide when, by ending the coordinator.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
