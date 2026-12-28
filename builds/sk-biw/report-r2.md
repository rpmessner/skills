# sk-biw, step 5: build it into the tool

Commit `8d7c61ca` on `docs/sk-biw-5-build-it-into-the-tool`. `build-the-lever`, `encode-lessons-in-structure`, and `lessons` now point to **Build it into the tool** in `~/dev/AGENTS.md`. Removed the script exemptions and the check-first recipe. One-off scratch work stays allowed. Updated the README and skill references that cited the old guidance; kept upstream provenance pins.

`python3 scripts/check.py` found zero errors. `git diff --check` and the search for stale script exemptions and check-first wording passed. No full suite or live agent trial ran. `catalog.toml`, scripts, hooks, and ticket records are unchanged.

To try it, follow the `lessons` skill for a repeated correction caused by a missing docket capability. It should propose a fix in docket and record the lesson, not propose a wrapper or hook.
