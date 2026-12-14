## Summary

One global coordinator that owns no repo: `coordinator-start --global` starts, reuses, focuses and resumes it, and a new role file says the little it may do.

```text
coordinator-start --global [--focus] [--fresh]     -> "global: started at A" | "global: already running at A"
coordinator-start --global --focus --expect A       -> "global: focused A", never starts; refusal: one stderr line, exit 1
coordinator-start --global <repo>                   -> usage error, exit 2
  terminal: name and space "global", home folder, label role=global-coordinator, session label
  hang-up and resume as for repos, printed with "global:"
  repo lookups match only role=coordinator, the global lookup only role=global-coordinator
  repo forms unchanged, including focusing the reported global address for a repo (docket still sends it)

skills/dispatch/global.md (the global coordinator's start prompt points here)
  for each notice, read docket coordinator --json
    repo has a live coordinator -> pass the notice to it and stop, even for an approved pull request
    repo has none               -> tell the owner once, with the command to start one, listing its
                                   ready tickets and build questions; merge only a pull request he
                                   approved, after checking the record: gh pr merge <n> --merge --repo owner/name
  never launches or steers builds, answers a build's question, or changes a repo's records
```

## Try it

After merge, and when you are ready to replace the current docket coordinator as you chose:

```sh
coordinator-start --global --focus
```

You should see `global: started at <address>` and a new Claude terminal named `global` come to the front; it should read its role file and wait. Run it again: `global: already running at <same address>`. Starting from a repo still gives that repo's own coordinator. The docket window's global control needs docket's side (docket-dnc.43) installed.

## Evidence

- **Before:** `--global` was an unknown flag; five fresh sessions told only "you are the global coordinator" and given four items (an approved pull request, a ready ticket and a build question for a repo with no coordinator; a notice for a repo that has one) all behaved as a repo coordinator: close-out, launch or hold, and a docket question. 0 of 5.
  **After:** 5 of 5 ran only the cross-repo merge for the approved pull request, told the owner once that the repo has no coordinator with the start command, left the ticket and the question alone, and passed the fourth item to that repo's coordinator.
- Real Herdr with a waiting shell in place of Claude: `global: started at t1dt`, `global: already running at t1dt`, and a made-up address refused with one line, exit 1. The terminal had name `global`, the home folder, `role=global-coordinator`, space `global` and a session label.
- Nine new launcher tests failed first; the 25 existing ones are unchanged. 157 dispatch script tests and `python3 scripts/check.py` were rerun by `closeout.py publish` on the merged branch. Dispatch SKILL.md is 9,750 of 9,800 bytes.

**Not verified:** no real global coordinator has been started, no real merge has been made by one, and the docket window's side is not installed. The sessions were given an approval already verified, so the approval check in the role file was not exercised.

## Merge Danger

**Door:** two-way

**Blast Radius:** coordinators

Nothing changes until someone runs `--global`. The current docket coordinator has no role label and is not adopted: the first `--global` start creates a second, separate terminal.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
