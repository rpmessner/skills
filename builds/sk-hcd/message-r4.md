# sk-hcd: docket coordinator's review (t805, 2026-12-26)

Review only. Nothing filed, no Go.

## Which parts of rows 1-4 already exist in docket

**Row 1 (ask.py, instruct.py, file-design-question.py).** Most of the record side exists. The scripts mostly add rules on top.
- Already in docket: `docket question new|show|ls`, `docket step create|list`, `docket release`, `docket hold`, and typed instructions (`docket instruction abandon|list|outcome`; see `docket instruction --help`). It also validates design questions: evidence order, 1-16 images, "name each pictured change in the ask".
- ask.py adds (ask.py:165-297):
  - finding an open ask that matches (`pending`, `same_ask`, `file_or_reuse`), so one ask makes one record;
  - a checkout git lock (`checkout_lock`, `repo_lock`);
  - `docket release` when a new ask replaces a hold;
  - the step-machine check.
  The reuse rule and the lock belong in docket: `docket question new` and `docket step create` should refuse or reuse a duplicate themselves.
- instruct.py adds ordinary instructions, the `[instruction <id>] … acting|seen|done|paused` notes it parses (instruct.py:77-336), plus stop and resume. Docket's `instruction` command types only abandon. Ordinary instructions and their outcomes fit as a docket instruction kind.
- instruct.py's `terminal()` (instruct.py:205-227) reads `hc ls`/`hc get`. That is Herdr glue and stays in skills.
- file-design-question.py (108 lines) mostly parses a dispatch build report's `Image:` lines into `--design-options` (`load_proposal`, :18-68). That is dispatch's report format, not a docket record. **I'd leave it in skills** (see Refuse).

**Row 2 (go-state.py).** About half exists, under other names.
- Already in docket:
  - `docket ready --go --json`, with each ticket's `pickup`: unclaimed, held, granted, waiting_for_slot, in_review, needs_design and why;
  - `docket stalled`: Go tickets with no progress, which already reads terminals and pull requests and reports missing data;
  - `docket coordinator --json`;
  - `docket capacity`.
- go-state.py combines those and adds:
  - hold aging and clearability (`hold_state`, :103);
  - finished epics (:213);
  - unreported and stopped builds from `loop.md` and report and brief times (:175, :229-332);
  - board-limit holds (:405);
  - research send-backs (:460);
  - /tmp pressure (:520-560).
- Hold state, finished epics, board-limit holds and research send-backs are reads of docket records. They fit as fields on `docket ready --go --json`.
- Stopped and unreported builds overlap `docket stalled`. Docket may read Herdr labels (root AGENTS.md: "Docket may read Herdr"), so merging them into `stalled` is allowed. It reads `hc ls` at go-state.py:197 and :288.
- /tmp pressure is machine health, not a docket record. It stays in skills, or goes to dotfiles.

**Row 3 (slot code in launch.py).** The logic mostly exists in docket already. What launch.py holds is the client side.
- Docket has `docket slot ask|withdraw|self|redeem|launch-failed|release` and `docket capacity` with grants (`slots.rs`, `capacity.rs`, spec `docs/specs/build-slots.md`).
- launch.py:1614-1954 reads the capacity snapshot, then:
  - finds the grant (`grant_for`, `require_grant`);
  - carries a finishing grant over (`inherited_finishing_grant`);
  - redeems it (`redeem_slot`);
  - re-checks before launch (`check_launching`);
  - releases it (`release_slot`).
- The move is small: one docket command such as `docket slot check <ticket> --job <job>` that does require-grant, inherit and redeem in one step. launch.py then calls it.

**Row 4 (record and document publishing in closeout.py).** Partly exists.
- Docket owns the records merge policy: `records_merge`, and `records_only` in `docket pull show`.
- Docket also owns the change-document filter: `publish_document` in `crates/docket-core/src/pull/merge_types/gate_carry.rs`. docket-ivk is changing it right now.
- closeout.py builds the documents, the records tree, the records branch, the commit and sync-main (`build_records` :1146, `write_documents` :1184, `records_branch` :2669, `records_tree` :2718, `records_commit` :2723, `sync_main` :2134).
- Which files are records, and what goes in a records tree, are docket decisions: move them as a docket read, e.g. `docket records plan --json`.
- Pushing a branch and opening the pull request are forge actions with a git push. Docket doesn't push today. **I'd keep the push and PR in skills** and move only the plan.

## Ticket split and epic

No open epic fits. The open docket epics are product work:
- docket-n0r: settings;
- docket-nwi: slot allocation; only nwi.22, the live week, is open;
- docket-p9m: merge strategy; p9m.12 and the p9m.19 collision pilot are open.

File one new docket epic, "Docket commands for dispatch's record code", with these children:

1. `docket question new` / `docket step create` reuse an open matching ask and take the checkout lock themselves (row 1, ask.py).
2. Ordinary instructions as a docket instruction kind, with outcome, stop and resume (row 1, instruct.py; Herdr lookup stays).
3. Go-queue fields on `docket ready --go --json`: hold state and clearability, finished epics, board-limit holds, research send-backs (row 2).
4. Stopped and unreported builds folded into `docket stalled` (row 2; /tmp pressure stays out).
5. `docket slot check` for grant, inherit and redeem in one command (row 3).
6. `docket records plan` for change documents and the records tree; the push and PR stay in skills (row 4).

Each ticket is the docket half only. Skills files its own "switch callers, leave a forwarding script" ticket, blocked by the matching docket ticket, as you proposed.

## Conflicts with n0r, nwi, p9m

- **docket-n0r.10** (move projects over) is blocked by sk-04s.3, sk-04s.4 and sk-04s.10. That skills work teaches launch.py, closeout.py and go-state about settings (Go by settings from n0r.4 is in; started_by is sk-04s.7). Rows 2, 3 and 4 move the same code. Start rows 2-4 only after n0r.10 closes, or the two efforts rewrite the same functions at once. Skills can confirm which sk-04s tickets edit go-state.py.
- **docket-nwi.22** (live week check, held until after 2026-12-27) measures slot behavior. Moving row 3 during that week confounds the measurement. Row 3 goes after nwi.22.
- **docket-p9m.19.4 / .5** (collision pilot, then one enforced week) exercise grant revalidation, slot redeem and launch-failed: the `verify-collisions` skill's trigger list. Row 3 goes after p9m.19.5.
- **docket-p9m.12** (live week of merge friction) measures the records and merge path. Row 4 goes after p9m.12, and after docket-ivk merges (same filter).
- Row 1 conflicts with none of them.

## Refuse, reorder, split

- **Refuse:** moving file-design-question.py's report parsing into docket. It reads dispatch's report format (`Image:` lines), which docket doesn't own. Docket already validates the question itself.
- **Refuse:** moving git push and PR creation into docket (row 4). Keep "docket records, glue publishes".
- **Refuse:** moving /tmp pressure from go-state into docket.
- **Split:** row 1 into ask (reuse and lock) and instruct (ordinary instructions). Row 2 into ready fields and stalled. Row 4 into a docket plan plus a skills push.
- **Reorder:**
  - Row 1 can start right after fm-0v5.11, since nothing in docket conflicts.
  - Row 2 after docket-n0r.10.
  - Row 3 after nwi.22 and p9m.19.5.
  - Row 4 after p9m.12 and docket-ivk.
  - So: 1, then 2, then 3 and 4, rather than 1+2 then 3+4.
- **Agree:** the gate runner and coordinator-start stay in skills. They start processes and terminals. docket's callers are `gate_locks.rs:939` (closeout.py) and `coordinators.rs:117`, `paired.py:25` (coordinator-start). Those paths stay stable if the scripts stay.
- **Note for dotfiles:** `stalled-go.py:62` and `role_commands.py` name go-state.py and instruct.py. Their switch goes in the same step as the skills caller switch.
