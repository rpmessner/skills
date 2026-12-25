# Review: sk-nrc

## Round 1 (at 40fefac)
- Retire cleanup, the near-quota wake item, the second-copy guidance and the `check_publish` hint are all in place, and tested.
- **Important (Risk):** `session_scratchpads` regex-scanned whole transcripts, so a quoted path from another session would match, and retire would remove that session's caches. Sent back.
- Minor: name `tmp_pressure` in the dispatch SKILL, and test the exe/maps held paths.

## Round 2 (at 63bc353)
- Each JSONL record is parsed, and only `attachment.snapshot.scratchpadDirectory` from the retired session is read. `test_quoted_scratchpad_text_never_names_another_session` covers a quoted foreign path.
- `open_paths(proc_root=…)` is tested with a fake `/proc` for `exe`, `maps` and `cwd`.
- `SKILL.md` names `tmp_pressure`.

## Risk
- Removal needs three things together: a valid `CACHEDIR.TAG`, the retired session's own structured scratchpad, and no live process holding the folder.
- Known, minor:
  - the warning uses filesystem usage, not the user quota;
  - go-state walks `/tmp` while above the threshold;
  - a relaunched build's earlier sessions aren't cleaned, though the warning names them.

Result: pass.
