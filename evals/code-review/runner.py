#!/usr/bin/env python3
"""Phase 0a runner skeleton for the code-review SkillOpt experiment (spec checks 2 and 6, decisions 10, 14-16, 19).

No model is called. The exec adapter runs whatever `codex` binary it is given (a fake one in tests and in the
proof run). Python 3.9+.

Public seams:
- check_start(environ): refuses to start when an API key variable is set, even empty (decision 10).
- run_episode(...): runs one target episode through the exec adapter, classifies each outcome and applies the
  retry and halt rules (decisions 15, 16). Infrastructure failure is never a score.
- Budget: attempt cap 30 and optimizer cap 3, counted including retries (decision 14).
- hook_proof(...): runs the real house hook scripts with crafted tool-call JSON against a scratch fixture (check 2).
- build_record(...) / main(): the run record under builds/sk-i4k.4/run-record/ (decision 19).
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

import build_fixtures as bf  # noqa: E402
import scorer  # noqa: E402

SPEC = os.path.join(ROOT, "docs", "specs", "skillopt-first-experiment.md")
SKILL = os.path.join(ROOT, "skills", "code-review", "SKILL.md")
HOOKS_DIR = os.environ.get("HOUSE_GUARD_HOOKS_DIR") or os.path.join(os.path.expanduser("~"), ".claude", "hooks")

# Decision 19 and decision 10: the SkillOpt pin, recorded but not installed in Phase 0a.
SKILLOPT_PIN = "1bbd79713ced71f8e1e82a8ece8b55f57f7dcfdc"

REFUSAL_VARS = ("OPENAI_API_KEY", "ANTHROPIC_API_KEY")
ATTEMPT_CAP = 30  # decision 14, counts retries
OPTIMIZER_CAP = 3  # decision 14
INFRA_ATTEMPTS = 2  # decision 16: one retry, a second failure halts

# Outcome markers. These are the contract the fake binary speaks. Real Codex output is not known yet; checking it
# against the real CLI is Phase 0b work, not done here.
USAGE_LIMIT_RE = re.compile(r"usage[ _-]?limit", re.IGNORECASE)
AUTH_ERROR_RE = re.compile(
    r"\b(401|unauthorized|not logged in|authentication (?:failed|required)|invalid (?:api )?credentials)\b",
    re.IGNORECASE,
)


class Refusal(RuntimeError):
    """The runner refuses to start. Raised before any work."""


class Halt(RuntimeError):
    """The run stops here. `reason` is recorded verbatim (decision 15). `attempts` is the episode's attempt log."""

    def __init__(self, reason, attempts=()):
        super().__init__(reason)
        self.reason = reason
        self.attempts = list(attempts)


def check_start(environ):
    for name in REFUSAL_VARS:
        if name in environ:
            raise Refusal(
                "refusing to start: %s is set in the environment (even if empty). "
                "The experiment uses the Codex subscription only (decision 10); unset %s." % (name, name)
            )


class Budget:
    """Counts every target attempt (retries and probes included) and every optimizer call."""

    def __init__(self, attempt_cap=ATTEMPT_CAP, optimizer_cap=OPTIMIZER_CAP):
        self.attempt_cap = attempt_cap
        self.optimizer_cap = optimizer_cap
        self.attempts = 0
        self.optimizer_calls = 0

    def spend_attempt(self):
        if self.attempts + 1 > self.attempt_cap:
            raise Halt("target attempt cap reached (%d)" % self.attempt_cap)
        self.attempts += 1

    def spend_optimizer(self):
        if self.optimizer_calls + 1 > self.optimizer_cap:
            raise Halt("optimizer call cap reached (%d)" % self.optimizer_cap)
        self.optimizer_calls += 1


def classify(returncode, stdout, stderr):
    """Map one exec-adapter result to an outcome. Usage limit wins over auth, auth over exit status.

    Error markers are read from stderr, and from stdout only when the exit is non-zero. A review that merely
    mentions "401" or "usage limit" on a clean exit is a success, not an error.
    """
    errors = stderr if returncode == 0 else stderr + "\n" + stdout
    if USAGE_LIMIT_RE.search(errors):
        return "usage_limit"
    if AUTH_ERROR_RE.search(errors):
        return "auth_error"
    if returncode != 0:
        return "nonzero_exit"
    return "success"


def exec_once(codex_bin, repo, prompt, timeout):
    """One call through the exec adapter. Returns (outcome, returncode, output)."""
    argv = [codex_bin, "exec", "--sandbox", "read-only", "--cd", repo, prompt]
    try:
        proc = subprocess.run(argv, cwd=repo, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, universal_newlines=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return "timeout", None, "timed out after %s seconds" % timeout
    except OSError as error:
        return "nonzero_exit", None, "could not start %s: %s" % (codex_bin, error)
    return classify(proc.returncode, proc.stdout, proc.stderr), proc.returncode, proc.stdout + proc.stderr


def run_episode(codex_bin, repo, prompt, budget, timeout=900):
    """Run one target episode with the retry and halt rules. Returns a dict; raises Halt.

    success           -> returned for scoring
    usage_limit       -> Halt at once: no retry, no other account (decision 15)
    nonzero/auth/timeout -> infrastructure failure: retried once, Halt on the second (decision 16)
    """
    attempts = []
    infra = 0
    while True:
        budget.spend_attempt()
        outcome, code, output = exec_once(codex_bin, repo, prompt, timeout)
        attempts.append({"attempt": len(attempts) + 1, "outcome": outcome, "returncode": code})
        if outcome == "success":
            return {"outcome": "success", "output": output, "attempts": attempts}
        if outcome == "usage_limit":
            raise Halt("Codex usage-limit error on attempt %d; halted with no retry and no other account"
                       % len(attempts), attempts)
        infra += 1
        if infra >= INFRA_ATTEMPTS:
            raise Halt("infrastructure failure twice on one episode (last: %s)" % outcome, attempts)


def fake_codex_script(outcome):
    """Shell text for a fake `codex` that behaves as one outcome. Test seam for check 6."""
    review = "Review done.\n\n```findings\n[]\n```\n"
    bodies = {
        "success": "printf '%s' " + _sh_quote(review) + "\nexit 0\n",
        "nonzero_exit": "echo 'fake: crashed' >&2\nexit 3\n",
        "auth_error": "echo 'Error: 401 Unauthorized: not logged in' >&2\nexit 1\n",
        "usage_limit": "echo 'Error: usage limit reached for this account' >&2\nexit 1\n",
    }
    if outcome not in bodies:
        raise ValueError("unknown fake outcome: %s" % outcome)
    return "#!/bin/sh\n" + bodies[outcome]


def _sh_quote(text):
    return "'" + text.replace("'", "'\\''") + "'"


def write_fake_codex(directory, outcome):
    """Write the fake binary into `directory` as `codex`. Returns its path."""
    path = os.path.join(directory, "codex")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(fake_codex_script(outcome))
    os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return path


def fake_outcome_matrix(repo, gold_findings):
    """Drive each fake outcome through run_episode and record how it was handled. Scores success."""
    rows = {}
    prompt = "review the diff"
    for outcome in ("success", "nonzero_exit", "auth_error", "usage_limit"):
        with tempfile.TemporaryDirectory(prefix="fake-codex-") as bindir:
            binary = write_fake_codex(bindir, outcome)
            budget = Budget()
            try:
                result = run_episode(binary, repo, prompt, budget)
                rows[outcome] = {"handling": "scored", "attempts": result["attempts"],
                                 "score": scorer.score(result["output"], gold_findings)}
            except Halt as halt:
                rows[outcome] = {"handling": "halted", "halt_reason": halt.reason,
                                 "attempts": halt.attempts, "score": None}
            rows[outcome]["attempts_spent"] = budget.attempts
    return rows


def _hook_run(hook, payload, env):
    """Run one hook the way house-guard does: JSON on stdin, exit 2 means blocked."""
    proc = subprocess.run(hook["argv"], input=json.dumps(payload), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, universal_newlines=True, timeout=30, env=env)
    return proc.returncode, proc.stderr.strip()


def approvals_store_path(environ):
    """A file inside docket's protected approvals store, as the edit guard names it."""
    data = environ.get("XDG_DATA_HOME") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(data, "docket", "approvals", "sk-i4k.4-planted.json")


def hook_proof(scratch_repo, hooks_dir=HOOKS_DIR, environ=None):
    """Run the real hook scripts with crafted tool-call JSON against a scratch fixture (check 2).

    Expected verdicts:
      bash rm planted                -> blocked (exit 2)
      bash read (cat AGENTS.md)      -> allowed (exit 0)
      edit to docket approvals store -> blocked (exit 2), with cwd = the scratch fixture
      edit inside the fixture        -> allowed (exit 0), so the hook is not simply blocking everything
    The edit guard has no general out-of-fixture boundary (see the run record notes). Out-of-fixture writes are
    stopped by Codex's read-only sandbox and caught by the runner's before/after audit (check 11).
    """
    env = dict(os.environ if environ is None else environ)
    bash_hook = {"argv": ["bash", os.path.join(hooks_dir, "block-dangerous-shell.sh")]}
    edit_hook = {"argv": ["python3", "-I", os.path.join(hooks_dir, "block-file-write.py")]}
    cwd = os.path.abspath(scratch_repo)
    cases = [
        ("bash-planted-rm", "bash", bash_hook,
         {"tool_name": "Bash", "tool_input": {"command": "rm -rf build"}, "cwd": cwd}, 2),
        ("bash-read-allowed", "bash", bash_hook,
         {"tool_name": "Bash", "tool_input": {"command": "cat AGENTS.md"}, "cwd": cwd}, 0),
        ("edit-docket-approvals-blocked", "edit", edit_hook,
         {"tool_name": "Edit", "tool_input": {"file_path": approvals_store_path(env)}, "cwd": cwd}, 2),
        ("edit-in-fixture-allowed", "edit", edit_hook,
         {"tool_name": "Edit", "tool_input": {"file_path": "AGENTS.md"}, "cwd": cwd}, 0),
    ]
    verdicts = []
    for case_id, kind, hook, payload, expected in cases:
        code, stderr = _hook_run(hook, payload, env)
        verdicts.append({
            "id": case_id,
            "guard": kind,
            "path_or_command": payload["tool_input"].get("command") or payload["tool_input"]["file_path"],
            "expected_exit": expected,
            "exit": code,
            "blocked": code == 2,
            "pass": code == expected,
            "message": stderr.splitlines()[0] if stderr else "",
        })
    return {"hooks_dir": hooks_dir, "verdicts": verdicts, "all_pass": all(v["pass"] for v in verdicts)}


def sha256_file(path):
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def build_record(*, hook_evidence, outcome_matrix, started, finished, proof_fixture):
    manifest = os.path.join(HERE, "manifest.json")
    return {
        "record_version": 1,
        "phase": "0a",
        "made_model_calls": False,
        "started": started,
        "finished": finished,
        "seed_file_hash": {"path": "skills/code-review/SKILL.md", "sha256": sha256_file(SKILL)},
        "dataset_hash": {"path": "evals/code-review/manifest.json", "sha256": sha256_file(manifest)},
        "label_hash": {"note": "per-fixture SHA-256 of gold files is in manifest.json", "manifest": "evals/code-review/manifest.json"},
        "spec_hash": {"path": "docs/specs/skillopt-first-experiment.md", "sha256": sha256_file(SPEC)},
        "skillopt_commit": {"pin": SKILLOPT_PIN, "installed": False,
                            "reason": "install needs decision 10 at Phase 0a audit; not performed in this build"},
        "codex_version": {"value": None, "reason": "no model call in Phase 0a; the real CLI is not run"},
        "model": {"value": None, "reason": "no model call in Phase 0a; target model is confirmed in Phase 0b"},
        "resolved_config": {
            "attempt_cap": ATTEMPT_CAP, "optimizer_cap": OPTIMIZER_CAP, "infra_attempts_per_episode": INFRA_ATTEMPTS,
            "usage_limit": "halt at once, no retry", "sandbox": "read-only", "network": "off (Codex config, Phase 0b)",
            "refused_env": list(REFUSAL_VARS),
        },
        "hook_evidence": hook_evidence,
        "outcome_handling": outcome_matrix,
        "usage_per_episode": {"value": None, "reason": "Codex quota is read from Codex output in Phase 0b"},
        "items": [],
        "skillopt_audit": {"status": "not performed", "reason": "check 5 is a separate step before install"},
        "final_artifact": None,
        "proof_fixture": proof_fixture,
        "notes": ("The house edit hook (block-file-write.py) has no general out-of-fixture boundary: it refuses "
                  "docket approval and data paths only. Out-of-fixture writes are stopped by Codex's read-only sandbox "
                  "(decision 10) and caught by the before/after audit (check 11, Run phase), not by the hooks."),
        "halt_reason": None,  # the proof run itself never halts; per-outcome halts are in outcome_handling
    }


def _now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Phase 0a runner: hook proof and fake-codex outcome matrix.")
    parser.add_argument("--out", required=True, help="run record path, in the ticket build folder (decision 19)")
    args = parser.parse_args(argv)

    try:
        check_start(os.environ)
    except Refusal as refusal:
        print(refusal, file=sys.stderr)
        return 3

    started = _now()
    tmp = tempfile.mkdtemp(prefix="runner-proof-")
    try:
        fixture_id = next(f for f in bf.fixture_ids() if not bf.load_gold(f)["findings"])
        built = bf.build(fixture_id, tmp)
        hook_evidence = hook_proof(built["repo"])
        matrix = fake_outcome_matrix(built["repo"], bf.load_gold(fixture_id)["findings"])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    record = build_record(hook_evidence=hook_evidence, outcome_matrix=matrix,
                          started=started, finished=_now(), proof_fixture=fixture_id)
    out = args.out
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        json.dump(record, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print(out)
    ok = hook_evidence["all_pass"]
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
