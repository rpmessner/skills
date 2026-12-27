---
id: sk-xr6.108
title: "Close-out retries GitHub's burst limit instead of stopping halfway"
type: task
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged in PR 386"
stage: "end"
---

## For you
Close-out steps that hit GitHub's short-burst limit wait and retry on their own, so a publish or merge doesn't stop halfway and need a coordinator to rerun it.

## Why now
On 2026-12-25, with five builds, foreman's runner and docket's pull watcher all active, GitHub's GraphQL burst limit refused:
- `closeout.py approved sk-xr6.104` twice, about 10 minutes in all;
- sk-xr6.107's `pull_request` step five times, about 15 minutes.

The hourly quota had over 3,700 of 5,000 calls left each time. The coordinator wrote throwaway retry loops (`approved-retry.sh`, `publish-retry.sh`) to get through.

## Touches
- `skills/dispatch/scripts/closeout.py`: where `gh` GraphQL calls report "rate limit exceeded" (`approved`, `publish`'s `pull_request`, `regate`), retry with backoff up to a bounded time before refusing. Honour `Retry-After` or `x-ratelimit-reset` when GitHub gives them.
- Tests with a fake `gh` that fails with the burst message, then succeeds.

## Leaves alone
- The pinned merge command, which the coordinator runs alone.
- Hourly quota exhaustion, which still refuses with the reset time.

## How to check
- A fake `gh` that fails twice with the burst message lets `approved` and `publish` finish without a rerun.
- A fake that keeps failing makes them refuse after the bound and print the rerun command, as today.

## Risk or cost
A longer wait inside a close-out step; it's bounded.

## Visual change
No
