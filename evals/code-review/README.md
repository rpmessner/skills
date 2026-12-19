# Code-review fixtures and scorer (SkillOpt Phase 0a)

Twelve seeded code-review fixtures, frozen gold labels, and a deterministic scorer. No model is involved.
Spec: `docs/specs/skillopt-first-experiment.md` (decisions 2–7, acceptance checks 1, 3, 4).

## Layout

- `fixtures/<id>/` — `fixture.json` (split, bug family, clean control, delete list), `base/` and `head/` (the files the commit adds or changes). Three splits of four: `train`, `selection`, `test`. Each split has one Standards, one Spec, one Risk seeded fixture and one clean control.
- `common/` — `AGENTS.md` (standards with stable rule IDs STD-01…04) and `request.txt`. Copied into every fixture.
- `gold/<id>.json` — gold findings. Never copied into a generated repository.
- `build_fixtures.py` — builds each fixture as a git repo in a directory you name. Base and head commits have fixed metadata, so SHAs are stable. The skill's `references/` is copied in.
- `manifest.json` — frozen SHA-256 of each fixture's source and gold file, and the base and head SHAs.
- `scorer.py` — `score(review_text, labels)` and `split_mean(scores)`.

## Findings block (output contract, decision 5)

A review ends with a fenced block whose info string is `findings`. Its body is a JSON list, one object per finding, with `axis` (`standards`, `spec` or `risk`), `rule`, `file` and `lines` (`"12"` or `"12-18"`). `[]` means no findings. A missing or unparsable block scores 0 as a format failure.

## Commands

    python3 -m unittest discover -s evals/code-review
    python3 evals/code-review/build_fixtures.py --out <dir>   # build all twelve for inspection
    python3 evals/code-review/build_fixtures.py --freeze      # rewrite manifest.json

`--freeze` changes the frozen hashes. Run it only before a seed run. After a seed run starts, a change to a fixture, label, or `references/` is a new run.
