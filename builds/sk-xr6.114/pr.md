## Summary

Close-out's trial checkout and records worktree are now created under /var/tmp by default, so a publish or regate no longer fills the /tmp RAM disk. An explicit `TMPDIR` still wins, and a machine without a writable /var/tmp falls back to tempfile's default (sk-xr6.114).

```
closeout.py
+ def scratch_parent(env=os.environ, var_tmp='/var/tmp'):
+     TMPDIR if set → /var/tmp if writable → None (tempfile default)
  records_tree:  mkdtemp(prefix='closeout-', dir=scratch_parent())
  trial_tree:    TemporaryDirectory(dir=scratch_parent())
```

## Evidence

- On 2026-12-26 docket's docket-n0r.4 regate built about 17 GB of trial checkout under /tmp (a tmpfs), filling it to 72% and failing skills' go-state tests. Docket's coordinator suggested close-out choose /var/tmp itself, rather than each coordinator exporting TMPDIR.
- `test_closeout.ScratchParentTest`: 4 tests (unset, empty, explicit TMPDIR, missing /var/tmp), OK.
- All eight repo gates pass at 1e0c692c (`builds/sk-xr6.114/gates.json`).

## Merge Danger

**Door:** two-way. Only the parent folder of two temporary worktrees changes; reverting puts them back on the default tempdir.

**Blast Radius:** every coordinator's `closeout.py publish`, `regate` and `records` runs. A trial now uses disk under /var/tmp instead of RAM. Nothing looks for these checkouts under /tmp.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
