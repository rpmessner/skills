# sk-xr6.99 report: the factory stage-log check leaves FactoryTables.tla dirty

Worktree: `~/dev/utils/skills-worktrees/sk-xr6.99-tla-drift`, branch `fix/sk-xr6.99-tla-drift`.
Fix commit: `bab2146b` (HEAD, one commit on `576e0235`). Tree clean after the gate.

## Cause

`mutants.py` wrote each mutant's broken table into the tracked `.claude/skills/verify-factory-stage-log/FactoryTables.tla`, and put the real table back only in a `finally` block. A process that is killed (SIGKILL, or SIGTERM with Python's default handler) skips `finally`, so the mutated table stays in the tree. The mutant that drops `('startup fallback', 'prepare')` is the one that removes exactly the row sk-78y saw disappear.

`check.py`'s own render is deterministic. `tables.render()` sorts both rows and edges, and `FACTORY_STEPS` is one literal dict in `launch.py:716` that nothing else mutates. Re-inserting a popped key (what a mutant restore does) moves it to the end of the dict, but the sorted render does not change. I found no environment-dependent import or cache.

I did not observe sk-78y's dirty run directly. Its report says the first gate runs left the row removed and a later run did not. The gate log I could read (`builds/sk-78y/gate-fail-1.log`) is a `test_check.py` failure, not this drift. The kill mechanism is the one that produces this exact symptom, and it is reproduced below. It is an inference that it is what happened in sk-78y.

## Evidence (commands and results)

Repro, on a clone of the pre-fix HEAD (`~/…/scratchpad/clean`, under `/tmp/claude-1000/s/068627612946/scratchpad/`):

1. `python3 .claude/skills/verify-factory-stage-log/check.py` twice: exit 0 both times, `git status --short` empty both times. No repro on the normal path.
2. `python3 .claude/skills/verify-factory-stage-log/mutants.py` run to completion: exit 0, 27 caught, tree clean.
3. Kill test: `mutants.py` started in the background, then `kill -9` after the first poll that showed a dirty tree. Result: `FactoryTables.tla` modified, diff is `-Wildcard == {"end"}` / `+Wildcard == {}`, left behind by the first mutant. So a killed mutant run does leave the tracked file mutated.
4. Row-specific: a script applied `mutants.drop_row(('startup fallback', 'prepare'))`, wrote `tables.render()` to the tracked file, then `os._exit(137)` (what SIGKILL does: no `finally`). The `git diff` removes exactly `(<<"startup fallback", "prepare">> :> <<"build">>)`, which is the row sk-78y reported.
5. Input order: the new test `test_render_does_not_depend_on_row_order` shows that a drop/restore cycle leaves `tables.render()` byte-identical.

Red then green, on the pinning test:

- Red before the fix: `test_generated.py` → `test_mutant_run_leaves_the_committed_table_alone` fails. The tracked file after `collect()` under the row-drop mutant is missing the `startup fallback`/`prepare` line: the file's `StepRows` ends with the `startup fallback`/`design` row, then `====`.
- Green after the fix: `python3 .claude/skills/verify-factory-stage-log/test_generated.py` → `Ran 3 tests ... OK`.

After the fix, on a fresh clone of HEAD `bab2146b` (`~/…/scratchpad/final`):

- `check.py` run 1: exit 0, `git status --short` empty.
- `check.py` run 2: exit 0, empty.
- `mutants.py`: exit 0, empty.
- `check.py` after `mutants.py`: exit 0, empty.
- A `mutants.py` killed with `kill -9` mid-run (6 s in): `FactoryTables.tla` still byte-identical to HEAD; `check.py` afterwards exit 0.

## Decision: keep the committed file

I kept `FactoryTables.tla` committed and byte-identical to `tables.render()`. Reasons: the `/statechart` check in `SKILL.md` reads it next to `FactoryStageLog.tla`, so moving it out of the tree would break that reading step. The generator is pure, so the bytes are stable. `test_committed_table_is_what_check_writes` pins the equality. The generated file's bytes did not change in this build; the git diff of the file is empty.

## What changed

- `check.py`
  - `collect()` renders the table into each TLC temp folder, not into the checkout.
  - `main()` writes the committed file from the unmutated render, first thing, then collects.
- `mutants.py`: no longer writes the checkout, so the `try/finally` restore of the file is gone. The per-mutant `finally: restore()` stays, since it restores the in-memory code state.
- `SKILL.md`: says the committed file is the render byte for byte, that `mutants.py` writes nothing in the checkout, and how to run `test_generated.py`.
- `test_generated.py` (new, unittest, 3 tests): committed file equals the render; render independent of row order after apply/restore; a mutant run leaves the committed file bytes unchanged.
- `launch.py`: not changed. Cause is not there.
- `factory/factory.yaml`, dispatch behaviour: not changed.

## Review notes

Ran on the diff against `576e0235`, self-review in this session, no subagents.

- **Standards:** the code is plain 3.9-compatible Python (no new deps, no 3.10+ syntax). `shutil` and `Path` still used. The `mutants.py` restore is per mutant, so mutant state can no longer leak into the next mutant or the end.
- **Spec:** the ticket asks for determinism first, a committed file byte-identical to the check's write or moved out, a generator-made row, and a test that pins it. Each is covered: the row came from the generator, nothing hand-edited.
- **Risk:** no persistence format, wire format, public API or shared config change. The model's generated bytes are unchanged. No concurrency change.
- **Fixed:** the cause (mutant writes into the checkout), by the change above.
- **Open (nit, not fixed):** `check.py`'s own write of the committed file is a plain `write_text`, not atomic. A kill during that write could leave a truncated file. The next run rewrites the same bytes, so this is a narrow window. I left it, since the write is a single small file and the brief scopes the fix to the mutant path.

## Remaining work

None in this build. `sk-xr6.99` is for the coordinator to close after verification. I did not change its status. No new tickets: nothing discovered outside the seam.

Not verified: sk-78y's exact dirty run (see Cause). I reproduced the mechanism, not that run.

## Gates

Closeout gate, Herdr terminal `t7y0` (`hc run --bg`, exit 0, ended after `hc wait`), `TMPDIR=/var/tmp --gate-timeout 5400`, from `~/dev/utils/skills`. Passing HEAD `bab2146ba4700f2778d2fe99f98284906bcee250`.

```
(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.99 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/test_generated.py')
```

Result: `check_gate sk-xr6.99: ok`, `gates fix/sk-xr6.99-tla-drift: ok`. `builds/sk-xr6.99/gates.json` records exit 0 for all nine commands at `bab2146b`.

The ninth command (`test_generated.py`) is the added pin from the Done list; it is not in the brief's eight-command list.

Worktree status after the gate: clean.

Terminals: `t7y0` was the gate's own terminal and has ended (exit 0). No test sessions were started. No children.
