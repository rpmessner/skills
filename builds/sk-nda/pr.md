## Summary

The owner asked to put every unparented ticket under an epic, prune what no longer makes sense, and prioritise, group and link the rest. Ticket records only.

```text
sk-9ro  devserve (p1)
  sk-9ro.5 p1 building     register GW2 and We Go Next
  sk-9ro.3 p2  <- .5       build sessions use devserve for browser checks
  sk-7on   p3  <- .5       one live line left: cleanup passes first time on a real preview
  sk-qvy   p3  <- .5       one live line left: suite passes beside an unrelated preview
sk-nda  Docket alignment (new, p1)
  sk-d3m   p1              one command starts a coordinator; wake-up lines explained
  sk-nda.1 p1 (new)        remove foreman wording; name the ticket-tool skill for its job
  sk-hvo   p3              trim go-state.py now that docket reports stale claims
  sk-nda.2 p3 (new)        interview rounds outside chat become one docket question
sk-8d0  Guards (new, p2)
  sk-9rl   p2              hook refuses agent edits to docket's lint configuration
  sk-bw6   p2              house-guard tests for the branch ticket-id rule
sk-2f2  Skill upkeep (new, p3)
  sk-nb2   p2              README: waits on the owner reading it
  sk-0x2   p3              screenshots in pull requests: waits on a private-repo render
  sk-2f2.1 p3 (new)        port the three pstack changes the review recommends
  sk-eqk   p3              weekly intervention report
sk-i4k  SkillOpt           deferred: research only
```

Closed: sk-clh and sk-3iq (the files they name do not exist on this machine), sk-l6u (review done; ports are sk-2f2.1). Also carries the sk-9ro.5 round 2 brief and two answered question records.

## Evidence

- **Before:** 12 open tickets had no parent; two open epics.
  **After:** `docket ls` shows no open ticket without a parent except the five epics; `docket check`: valid.
- sk-bw6's note records that `node pi/house-guard/test.ts` now passes ("all ok"), so the 32-failure baseline in older build reports no longer applies.

**Not verified:** sk-9ro.3's priority was not raised: docket refused the edit until the owner runs the go-mark migration (`docket go --migrate`).

## Merge Danger

**Door:** two-way

**Blast Radius:** board

Closed tickets can be reopened; parents and priorities can be changed back.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
