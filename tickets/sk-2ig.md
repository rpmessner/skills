---
id: sk-2ig
title: "Prove the design gate end to end on one real visible change (with docket-nf6)"
type: task
status: open
priority: 1
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-14
closed: null
close_reason: null
---

Carried from sk-77y and sk-1el, whose code is merged (pull requests 80 and 86) but whose end-to-end acceptance has never been run. Docket's side is docket-nf6 (prove the handoff on one real marked ticket); docket-kln (the pick card) is installed at 8dc1f5a.

Acceptance: one real ticket that changes what a user sees goes through the whole path: label design; design-pack images on the pr-assets branch; 'docket question new --kind design' with pictured options; the owner picks on the card; launch.py start accepts the brief line TICKET QUESTION PROPOSAL OPTION (and refuses it before the pick); the build makes the change; closeout.py publish accepts a body with Tickets:/Design:/Visual change: and Before/After captures (and refuses one without); the owner approves and it merges. Record each observed refusal and allow. Any friction found is a ticket here or in docket.

Agree the ticket to use with the docket coordinator (t1fx); it needs a real visible change the owner wants.

## Notes
- 2026-12-14 docket: Backlog: Created without an approved epic
- 2026-12-14 user: 2026-12-14 from t1fx. Owner chose 're-pick each on the new card' for docket's five transition builds (docket-q-5534e41b805dde29): no exemption in skills. First real design question filed for docket-2jf: docket-q-c17ae1a724205591. Observed refusal on filing: 'question new --kind design' refused a proposal that reused one Before image URL in two options ('expected unique immutable design images in evidence order'): each option needs its own image file. Friction for skills: to-tickets / design-pack wording should say every pictured option has its own image files (no shared Before image); add when this proof closes.
- 2026-12-14 user: Observed 2026-12-14 (t1fx): (a) launch.py start refused a design-labelled ticket (docket-u7y) whose brief said None: 'design label and TICKET QUESTION PROPOSAL OPTION must agree'. (b) docket-2jf: owner first answered a proposal in writing ('I can't tell the difference', no approval); t1fx superseded it; owner then picked 'Tinted callout' on docket-q-224e0692db2569a5, design_approved true, proposal e5b4c5b5...19c4. (c) docket-2jf was published BY HAND as docket pull request 186 (body with Tickets, Design, two Visual change lines, Before/After rows), not through closeout.py publish: no observed publish allow or refusal yet; still owed. (d) Gap found: no way to launch the design pass itself for a labelled ticket -> sk-0ji.
- 2026-12-14 user: sk-0ji merged 2026-12-14 (pull request 90): design round now exists. Still owed for this proof: a real design round (docket-u7y), what the Go queue shows while it runs, and one observed closeout.py publish allow and refusal on a real design build.
