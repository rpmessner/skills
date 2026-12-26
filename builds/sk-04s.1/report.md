# sk-04s.1 report

## What changed (commit `4162e3ad` on fix/sk-04s.1-protect-approval-code)
Five paths added to `x-house.merge-types.protectedPaths` in `factory/factory.yaml`, to `REQUIRED_PROTECTED_PATHS` in `scripts/check_factory.py`, and to decision 6 in `docs/specs/merge-types.md`:
- `crates/docket-core/src/pull/` (docket verdict and rules code)
- `crates/docket-core/src/pull.rs` (**added beyond the brief**: it sits next to `pull/`, and docket's matcher does not treat the dir entry as covering it)
- `skills/dispatch/scripts/closeout.py`
- `skills/dispatch/scripts/loop_record.py`
- `agents/claude-hooks.json` (lives in dotfiles; the hook scripts are in dotfiles `agents/claude-hooks/`, already protected, so no extra dotfiles paths)

## Tests (tdd)
- Red first: with `REQUIRED_PROTECTED_PATHS` extended, the real `factory.yaml` failed `check_factory.py` with five "must include" errors, and 8 tests failed.
- New `test_real_factory_protects_approval_code` reads the real `factory/factory.yaml` and requires every required path.
- `test_factory_must_be_protected` now covers every required path: dropping any one fails the check, and the output names the path.
- Green after the `factory.yaml` edit: `-s scripts` gives 68 tests OK.

## Rename finding
Docket does check both sides of a rename. `merge_types.rs`, `check_changes`:
```
[Some(file.filename.as_str()), file.previous_filename.as_deref()]
```
Both names go through `protects_path`. That function matches a path equal to an entry, under it, or a parent of it. So no docket gap there. One coverage note: `crates/docket-core/src/pull.rs` is not under `pull/`, hence the extra entry.

## Before/after verdicts (`docket pull show <url> --json`)
PRs 371 and 377 give the same result before and after: `approved:false, head:null, reason:"unavailable"`. This is unchanged but weak evidence: docket could not read the PRs from the build shell, so the verdicts say nothing about recorded answers. Recorded answers are not touched, since only the factory table changed.

## Review
- Standards: list stays repo-relative and data-only; no new abstraction. Clean.
- Spec: all four listed groups covered, plus `pull.rs`. The brief's `dotfiles` hook paths needed nothing new.
- Risk (shared config): every project that reads skills' `factory.yaml` now treats a change to these files as production. A path in the list but absent from a repo is harmless. `closeout.py` and `launch.py` work (sk-4v2.1, sk-4v2.3) will now need Approve. That is the intended effect.
- Nothing open.

## Merge notes
- **Runner rebuild:** foreman must bump its pin when this merges. The coordinator tells foreman (t807).
- Sibling edits to `factory.yaml` (sk-xr6.106, sk-0kq.12) touch other regions, so expect a clean merge or a trivial one.

## Gates
Run from `~/dev/utils/skills` at HEAD `4162e3ad`; the output was `check_gate sk-04s.1: ok`. The terminal's final `EXIT=` line never showed, because I killed it after the ok line. The gate had already recorded.
```
python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.1 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```
Terminal started: t83n (killed).
