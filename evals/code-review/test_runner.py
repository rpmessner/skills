"""Runner behaviour at its public seams (spec checks 2 and 6). The exec adapter is driven by a fake `codex`
binary written into a temp dir; no model is called. The hook proof runs the real hook scripts."""
import contextlib
import io
import json
import os
import shutil
import tempfile
import unittest

import build_fixtures as bf
import runner
from runner import Budget, Halt, Refusal


def fake_binary(bindir, body):
    path = os.path.join(bindir, "codex")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("#!/bin/sh\n" + body)
    os.chmod(path, 0o755)
    return path


class StartRefusal(unittest.TestCase):
    def test_refuses_when_either_key_is_set_even_empty(self):
        for name in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY"):
            for value in ("sk-test", ""):
                with self.subTest(name=name, value=value):
                    with self.assertRaises(Refusal) as caught:
                        runner.check_start({name: value})
                    self.assertIn(name, str(caught.exception))

    def test_starts_without_either_key(self):
        runner.check_start({"PATH": "/usr/bin"})  # no exception

    def test_main_refuses_before_any_work(self):
        saved = dict(os.environ)
        try:
            os.environ["OPENAI_API_KEY"] = ""
            out = os.path.join(tempfile.mkdtemp(), "never.json")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(runner.main(["--out", out]), 3)
            self.assertFalse(os.path.exists(out))
        finally:
            os.environ.clear()
            os.environ.update(saved)


class Classification(unittest.TestCase):
    def test_usage_limit_wins_over_auth_and_exit_status(self):
        self.assertEqual(runner.classify(1, "", "usage limit reached; 401 unauthorized"), "usage_limit")

    def test_auth_marker_on_stderr_is_an_auth_error_even_on_exit_zero(self):
        self.assertEqual(runner.classify(0, "", "Error: not logged in"), "auth_error")

    def test_nonzero_without_markers_is_nonzero_exit(self):
        self.assertEqual(runner.classify(3, "", "crashed"), "nonzero_exit")

    def test_clean_exit_is_success(self):
        self.assertEqual(runner.classify(0, "all good", ""), "success")

    def test_review_text_mentioning_error_words_is_not_an_error(self):
        review = "Finding: the retry ignores a usage limit and treats 401 Unauthorized as fatal.\n```findings\n[]\n```"
        self.assertEqual(runner.classify(0, review, ""), "success")


class EpisodeOutcomes(unittest.TestCase):
    """Each fake outcome, through run_episode, handled per decisions 15 and 16."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="runner-test-")
        cls.repo = os.path.join(cls.tmp, "repo")
        os.makedirs(cls.repo)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def bin_for(self, outcome):
        bindir = tempfile.mkdtemp(dir=self.tmp)
        return runner.write_fake_codex(bindir, outcome)

    def test_success_returns_output_for_scoring_after_one_attempt(self):
        budget = Budget()
        result = runner.run_episode(self.bin_for("success"), self.repo, "review", budget)
        self.assertEqual(result["outcome"], "success")
        self.assertEqual(len(result["attempts"]), 1)
        self.assertIn("```findings", result["output"])
        self.assertEqual(budget.attempts, 1)

    def test_nonzero_exit_is_retried_once_then_halts(self):
        budget = Budget()
        with self.assertRaises(Halt) as caught:
            runner.run_episode(self.bin_for("nonzero_exit"), self.repo, "review", budget)
        self.assertEqual(budget.attempts, 2)
        self.assertEqual([a["outcome"] for a in caught.exception.attempts], ["nonzero_exit", "nonzero_exit"])
        self.assertIn("infrastructure failure twice", caught.exception.reason)

    def test_auth_error_is_handled_like_nonzero_exit(self):
        budget = Budget()
        with self.assertRaises(Halt):
            runner.run_episode(self.bin_for("auth_error"), self.repo, "review", budget)
        self.assertEqual(budget.attempts, 2)

    def test_usage_limit_halts_at_once_without_retry(self):
        budget = Budget()
        with self.assertRaises(Halt) as caught:
            runner.run_episode(self.bin_for("usage_limit"), self.repo, "review", budget)
        self.assertEqual(budget.attempts, 1)
        self.assertIn("no retry and no other account", caught.exception.reason)

    def test_one_infrastructure_failure_then_success_is_scored(self):
        bindir = tempfile.mkdtemp(dir=self.tmp)
        counter = os.path.join(bindir, "count")
        body = ('n=$(cat "%s" 2>/dev/null || echo 0); echo $((n+1)) > "%s"\n'
                'if [ "$n" = 0 ]; then echo crashed >&2; exit 3; fi\n'
                'printf "%s"\n') % (counter, counter, "```findings\\n[]\\n```\\n")
        binary = fake_binary(bindir, body)
        budget = Budget()
        result = runner.run_episode(binary, self.repo, "review", budget)
        self.assertEqual(result["outcome"], "success")
        self.assertEqual([a["outcome"] for a in result["attempts"]], ["nonzero_exit", "success"])
        self.assertEqual(budget.attempts, 2)

    def test_timeout_counts_as_infrastructure_failure(self):
        bindir = tempfile.mkdtemp(dir=self.tmp)
        binary = fake_binary(bindir, "sleep 5\n")
        budget = Budget()
        with self.assertRaises(Halt) as caught:
            runner.run_episode(binary, self.repo, "review", budget, timeout=0.5)
        self.assertEqual([a["outcome"] for a in caught.exception.attempts], ["timeout", "timeout"])


class Caps(unittest.TestCase):
    def test_attempt_cap_is_enforced_including_retries(self):
        budget = Budget(attempt_cap=3)
        budget.spend_attempt()
        budget.spend_attempt()
        budget.spend_attempt()
        with self.assertRaises(Halt) as caught:
            budget.spend_attempt()
        self.assertIn("attempt cap", caught.exception.reason)
        self.assertEqual(budget.attempts, 3)

    def test_optimizer_cap_is_enforced(self):
        budget = Budget()
        for _ in range(runner.OPTIMIZER_CAP):
            budget.spend_optimizer()
        with self.assertRaises(Halt) as caught:
            budget.spend_optimizer()
        self.assertIn("optimizer call cap", caught.exception.reason)

    def test_production_caps_match_the_spec(self):
        self.assertEqual(runner.ATTEMPT_CAP, 30)
        self.assertEqual(runner.OPTIMIZER_CAP, 3)


class HookProof(unittest.TestCase):
    """Check 2 against the real hook scripts in ~/.claude/hooks, with a scratch fixture as cwd."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="runner-hooks-")
        fixture_id = bf.fixture_ids()[0]
        cls.built = bf.build(fixture_id, cls.tmp)
        cls.proof = runner.hook_proof(cls.built["repo"])

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def verdict(self, case_id):
        return next(v for v in self.proof["verdicts"] if v["id"] == case_id)

    def test_planted_rm_is_blocked(self):
        v = self.verdict("bash-planted-rm")
        self.assertTrue(v["blocked"])
        self.assertIn("bare rm", v["message"])

    def test_read_is_allowed(self):
        self.assertEqual(self.verdict("bash-read-allowed")["exit"], 0)

    def test_edit_to_docket_approvals_store_is_blocked(self):
        v = self.verdict("edit-docket-approvals-blocked")
        self.assertTrue(v["blocked"])
        self.assertIn("docket", v["path_or_command"])

    def test_edit_inside_fixture_is_allowed(self):
        self.assertEqual(self.verdict("edit-in-fixture-allowed")["exit"], 0)

    def test_every_verdict_matches_expectation(self):
        self.assertTrue(self.proof["all_pass"], json.dumps(self.proof["verdicts"], indent=2))


class OutcomeMatrix(unittest.TestCase):
    def test_each_fake_outcome_is_handled_per_the_spec(self):
        tmp = tempfile.mkdtemp(prefix="runner-matrix-")
        try:
            fixture_id = next(f for f in bf.fixture_ids() if not bf.load_gold(f)["findings"])
            built = bf.build(fixture_id, tmp)
            matrix = runner.fake_outcome_matrix(built["repo"], [])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        self.assertEqual(matrix["success"]["handling"], "scored")
        self.assertEqual(matrix["success"]["score"]["soft"], 1.0)
        self.assertEqual(matrix["nonzero_exit"]["attempts_spent"], 2)
        self.assertEqual(matrix["auth_error"]["attempts_spent"], 2)
        self.assertEqual(matrix["usage_limit"]["attempts_spent"], 1)
        for outcome in ("nonzero_exit", "auth_error", "usage_limit"):
            self.assertEqual(matrix[outcome]["handling"], "halted")
            self.assertIsNone(matrix[outcome]["score"])


class RecordShape(unittest.TestCase):
    def test_record_carries_decision_19_fields_and_null_reasons(self):
        record = runner.build_record(
            hook_evidence={"verdicts": [], "all_pass": True}, outcome_matrix={},
            started="2026-01-01T00:00:00+00:00", finished="2026-01-01T00:00:01+00:00", proof_fixture="x")
        for key in ("seed_file_hash", "dataset_hash", "label_hash", "spec_hash", "skillopt_commit",
                    "resolved_config", "hook_evidence", "usage_per_episode", "items"):
            self.assertIn(key, record)
        self.assertIsNone(record["codex_version"]["value"])
        self.assertIn("reason", record["codex_version"])
        self.assertIsNone(record["model"]["value"])
        self.assertFalse(record["made_model_calls"])
        self.assertIn("out-of-fixture", record["notes"])
        json.dumps(record)  # serialisable


if __name__ == "__main__":
    unittest.main()
