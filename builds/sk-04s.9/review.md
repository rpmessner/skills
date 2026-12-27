# Review: sk-04s.9 at 1b01fec7 (base 06ffe736)

Coordinator review of the full diff (6 files, +225 −21), against foreman's five conditions.

## Standards
- Guards are named, read one docket field, and fail closed. FACTORY_STEPS rows follow the existing skip-key pattern. No findings.

## Spec
- Checked: docket computes review `applies` with the visual switch already applied (`docket-core/src/rules.rs:628`, `ticket.visual && !settings.visual_skips_review`). So `review_skipped` for a visible change already implies the switch is on. The visible review-and-try-it skip in `publish_skips_review` is consistent with decision 15. No finding there.
- **Important, design skip not logged off the needs_design path (your open item 1).** The runner row `launching → building [visible_and_not_picked, design_skipped]` needs the `skipped` design event in the log. Launch logs it only when the pickup is `needs_design`. If docket reports a skipped-design visible ticket as `unclaimed` (likely, since design doesn't apply), launch goes on and nothing is logged, and foreman's watcher disagrees. Fix: for any visible ticket without an approved or specified pick, launch asks `design_skip` and logs the event before `prepare → build`, whatever the pickup. Test it with pickup `unclaimed`.
- **Important, unexplained change to an existing row.** `building → writing_pr` with `review_not_required_and_non_visible` gained `log_publish`. That row's comment says publish logs the stage only after gates pass. The new visible skip row from building doesn't have it, but the new `reviewing → writing_pr [visible, try_it_skipped]` row does. Make the building rows consistent with today's behaviour: revert `log_publish` on the existing building row unless something requires it, and say which.
- Your open item 2 (docket's check-body and a skipped try-it): the coordinator is asking docket's coordinator.

## Risk
- Changes the factory table, so foreman needs a runner rebuild. Guard names and fields are listed for foreman.

Verdict: send back for the two Important items.
