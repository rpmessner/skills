## Summary

Deletes the one-time `tilde_records.py` script. It did its job: docket's coordinator rewrote 715 records with it, and every docket checkout now dry-runs to 0. Writers already record `~` themselves (sk-4v2.1), so nothing new needs it.

```diff
- skills/dispatch/scripts/tilde_records.py
- skills/dispatch/scripts/test_tilde_records.py
- closeout.md step 10 and recovery.md's tilde_records paragraph
```

Tickets: sk-4v2.4

## Evidence

- **Every checkout clean:** dry runs on every docket checkout under `~/dev` report `rewrite: 0`. `dotfiles-pushtests` only has staged new files, with no committed copy to compare.
- **No leftovers:** `rg tilde_records skills/` finds nothing.
- **Gates:** `python3 scripts/check.py` and the dispatch test suite pass.

## Merge Danger

**Door:** two-way

**Blast Radius:** one unused script and two doc paragraphs.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
