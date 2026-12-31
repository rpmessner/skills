# sk-ax0.13 build report

Commit `2a4692da` replaces Orient’s workspace scan with `docket ticket-state --all-projects --json` and keeps `docket ready` as the source of readiness in each main checkout. Step 3 names incomplete reads as unknown. Deleted `ready-repos.py` and its tests; no callers remain under `skills/`.

Verified: `python3 scripts/check.py`, `docket check`, and the dispatch and repo script suites (103 and 17 tests on both Python 3.14 and 3.9). From the main checkout, the live scan returned eight configured projects with no warnings or errors. `docket ready --json` and `docket ready --go --json` returned lists for all four non-parked main checkouts. All four were unswitched. The command guard blocked a scratch-config probe of a failed project, so I checked Docket’s source for the per-project `error` and `warnings` fields but did not exercise that path live.

To try it, run Orient from the main checkout after landing and check that Frontier groups ready tickets by repo and epic, leaving parked repos off the list. Docket’s registry does not discover unregistered checkouts or legacy foreman-only repos such as `ui-o-matic`; the old workspace scan did.
