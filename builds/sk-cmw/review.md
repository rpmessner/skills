# Review: sk-cmw

## Standards
- Stays within `protectedPaths`, the factory check and its tests. `REQUIRED_PROTECTED_PATHS` now requires both new paths, so a later edit can't silently drop them.

## Spec
- `docket.toml` and `.agents/closeout.toml` are added to `merge-types.protectedPaths`.
- Red first: three failures, including the real `factory.yaml` lacking `docket.toml`. Green after: 42 tests OK.
- **How docket reads the list:** docket's `FactoryPolicy::load` (`crates/docket-core/src/pull/merge_types.rs`) reads `x-house.merge-types.protectedPaths` from skills' `factory.yaml`. For a no-Approve type, a PR touching a protected path then needs the owner's Approve. That covers both adding and changing `.agents/closeout.toml`.
- **Coordinator fix:** `docs/specs/merge-types.md` decision 6 now lists the two new defaults too.
- **Recommendation, as the ticket asked:** leave docket's verdict code, `closeout.py`, `loop_record.py` and the hooks file off the list while docket, skills and dotfiles stay production.

## Risk
- This only widens what needs Approve; nothing becomes looser.
- **Pauses foreman's runner:** editing `factory.yaml` pauses it until its pin updates. Tell t807 at merge.
- **Not yet tried live:** `docket pull show` on a prototyping project. Check it on form-engine's next PR that touches `docket.toml`.

Result: pass.
