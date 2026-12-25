---
id: sk-xr6.103
title: "Dispatch tests read the real limit marks when XDG_STATE_HOME is set"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-25
close_reason: "Merged PR 378: test_closeout, test_instruct and test_ask isolate XDG_STATE_HOME and XDG_CACHE_HOME."
stage: "end"
---

## For you
The dispatch tests stop reading this machine's real limit marks when `XDG_STATE_HOME` is set, so they pass the same in any terminal.

## Why now
On 2026-12-25, after a terminal restart (Omarchy 7.3.10-6), the coordinator's shell had `XDG_STATE_HOME=~/.local/state`. PR 366's regate then failed 86 `test_closeout` tests with "launch: Command '['pi', '--list-models']' returned non-zero exit status 1." `model_fallback.STATE` honours `XDG_STATE_HOME`. The test env isolates `HOME`, `XDG_CONFIG_HOME` and `XDG_DATA_HOME` but not `XDG_STATE_HOME`. So `limits()` read the real `limited.json`, `launch prepare` asked the fake `pi` for its whole catalog, and the fake can't answer that. With `env -u XDG_STATE_HOME` the same test passes. Gates now pass or fail depending on the terminal.

## Touches
- `skills/dispatch/scripts/test_closeout.py`, `test_instruct.py` and `test_ask.py`: set `XDG_STATE_HOME` (and `XDG_CACHE_HOME`) under the test root, as `test_launch.py`, `test_go_state.py` and `test_harness_question.py` already do.
- Any other test module the suite shows failing with `XDG_STATE_HOME` set.

## Leaves alone
`model_fallback.py` and the real state path.

## How to check
- With `XDG_STATE_HOME=$HOME/.local/state` exported, `python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts` and `-s scripts` pass on both Pythons.
- The same with it unset.

## Risk or cost
Test-only.

## Visual change
No
