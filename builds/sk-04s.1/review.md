# Review: sk-04s.1 at 4162e3a

## Spec
- `protectedPaths` gains five entries:
  - docket's verdict code `crates/docket-core/src/pull/` and its sibling `pull.rs`. `pull.rs` goes beyond the brief and is accepted: docket's matcher doesn't treat `pull/` as covering it;
  - `closeout.py`;
  - `loop_record.py`;
  - `agents/claude-hooks.json` (dotfiles; the hook scripts are already covered by `agents/claude-hooks/`).
- `REQUIRED_PROTECTED_PATHS` and `merge-types.md` decision 6 list them too.
- Tests: red first, with five "must include" errors; 68 tests pass after.
- **Renames:** docket checks both names. `check_changes` passes `filename` and `previous_filename` through `protects_path`.
- **Verdicts:** read from the coordinator shell because the build couldn't. PRs 371 and 377 are both `approved: true, owner_approved`. Skills is production, so the wider list changes neither verdict. It only matters in Personal and Prototyping projects.

## Risk
- Changes `factory.yaml`, so foreman's runner pauses until its pin updates. Tell t807 at merge.
- Intended effect: changes to `closeout.py`, `loop_record.py` and docket's verdict code need Approve in every project type.

Result: pass.
