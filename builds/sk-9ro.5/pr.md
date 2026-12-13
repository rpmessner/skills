## Summary

A recipe for registering a Phoenix app with devserve, written while getting We Go Next to run as a preview, plus the owner's rule on what a preview may do outside itself.

```diff
 skills/devserve/
   SKILL.md            # + one pointer line to the recipe
   configuration.md
-    An app with external writes must refuse them under PREVIEW=1
+    A preview never writes, spends or acts outside itself without a user click;
+    outside reads are allowed
+    ## Add a Phoenix app   # runtime.exs overrides, scratch config, up/ls/down proof, hand-off
 builds/sk-9ro.5/
   apps.toml           # proposed entries for We Go Next and GW2; not installed
   report.md
```

No script changes. Nothing is installed by this pull request: the real `~/.config/devserve/apps.toml` belongs to dotfiles, and the We Go Next config change sits on a local branch in that repo.

## Evidence

- **Before:** no app could be previewed on this machine: no `apps.toml`, and We Go Next pinned port 4000 and forced SSL to Postgres in dev.
  **After:** from a We Go Next worktree with a scratch config, `devserve up` printed `http://127.0.0.1:4120`; `GET /` returned 200 with the app's page (captured in the build's evidence folder, empty state: "No Encounter Documents"); `devserve down <unit> --drop-db` left `LoadState=not-found` and no preview database. Done twice by the build. The coordinator confirmed afterwards that no previews or preview databases remain.
- The config loader accepts both proposed entries (`we_go_next` 4120-4129, `gw2` 4130-4139) and refuses an overlap: `devserve: overlapping ports: we_go_next and gw2`.
- `python3 -m unittest discover -s skills/devserve/scripts`: OK. `python3 scripts/check.py`: 0 errors.

**Not verified:**
- GW2: its repo has no commits, so no worktree exists to preview. Its entry and config change are proposals.
- The recipe was replayed by the build that wrote it, not by a second reader.
- Outside calls were audited by reading We Go Next's source, not by tracing traffic.
- The coordinator did not rerun the We Go Next preview.

## Merge Danger

**Door:** two-way

**Blast Radius:** docs

The reworded preview rule loosens the old one on purpose (owner's answer to question sk-q-31e65f5d4be9f933): a user-clicked outside call is now allowed in a preview.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
