# sk-cmw report

## What changed
Commit `ca124d9a` on `fix/sk-cmw-protected-paths`:
- `factory/factory.yaml`: `merge-types.protectedPaths` gains `docket.toml` and `.agents/closeout.toml` (only that list).
- `scripts/check_factory.py`: `REQUIRED_PROTECTED_PATHS` now requires both, so a later edit cannot drop them.
- `scripts/test_check_factory.py`: the fixture table lists both, `test_factory_must_be_protected` covers both, and a new test checks the real `factory.yaml` lists and passes the check.

## Red/green
Red (before the fix, `python3 -m unittest test_check_factory` in `scripts/`): 3 failures. Two came from the `.agents/closeout.toml` and `docket.toml` subtests, because the check accepted a table without them. One came from the real `factory.yaml` not listing `docket.toml`. Green after: 42 tests OK.

## How docket reads the list
Verdict code is in docket (read-only, not changed): `crates/docket-core/src/pull/merge_types.rs`. `FactoryPolicy::load` reads `x-house.merge-types.protectedPaths` from skills' `factory.yaml` and merges it with the repo's own `protected_paths`. For a type with `owner_approve: false`, `Policy::check_changes` looks at every changed file, including both sides of a rename. A file that matches an entry returns `ChangeCheck::ProtectedPath`, so the verdict needs Approve. A match is an exact path, or a path under the entry as a directory, or a parent directory of the entry. So `docket.toml` and `.agents/closeout.toml` match both an add and a change. Nothing in docket changes: it picks the new entries up on its next read of `factory.yaml`. A PR touching neither file keeps its type's rule.

Not exercised end to end: I did not run `docket pull show` on a prototyping test project (the ticket's "How to check"). The coordinator may want to try that after merge.

## Factory pause (for the coordinator)
Editing `factory.yaml` pauses foreman's runner until its pin is updated and it is rebuilt. Tell foreman (t807) at merge.

## Review (Standards, Spec, Risk)
- Standards: the diff stays in the allowed files and follows the existing check style. No findings.
- Spec: both paths and both add and change cases covered by docket's matching. Findings: none.
- Risk: this is shared config. The change only widens what needs Approve, so no looser path is created. `docs/specs/merge-types.md` line 23 still names only the four old defaults. It is outside this build's allowed files, so I left it: worth a follow-up doc edit.
- Unverified: the live `docket pull show` check above.

## Recommendation on the other unprotected files
Leave docket's verdict code, `closeout.py`, `loop_record.py` and `agents/claude-hooks.json` off the list while docket, skills and dotfiles stay production. Add them in the same edit if any of them moves to a type that needs no Approve.

## Gates
Recorded at HEAD `ca124d9a9f0dca900562242fd1f8129d57c80d10`, run from `~/dev/utils/skills`, in terminal t813 (exit 0, `check_gate sk-cmw: ok`):

```
env -u XDG_STATE_HOME python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-cmw --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Terminal started by this build: t813 (exited).
