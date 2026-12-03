import json
import tempfile
import unittest
from pathlib import Path

from scripts.research_runner import run_verified


class ExecutionGateTests(unittest.TestCase):
    def test_review_only_after_pass_and_revision_rechecks(self):
        with tempfile.TemporaryDirectory() as tmp:
            calls = []

            def worker(prompt, session):
                if calls == ["verify"]:
                    self.assertIn("Missing artifact", prompt)
                if calls == ["verify", "verify", "review"]:
                    self.assertIn("Narrow the conclusion", prompt)
                    self.assertEqual(session, "worker")
                return "Candidate.", "worker"

            def verify(_):
                calls.append("verify")
                return (1, "Missing artifact") if len(calls) == 1 else (0, "Artifact checked")

            def reviewer(prompt):
                calls.append("review")
                self.assertIn("Artifact checked", prompt)
                self.assertIn("Candidate.", prompt)
                revise = len(calls) == 3
                return {"decision": "revise" if revise else "accept", "reason": "Scope checked",
                        "next_action": "Narrow the conclusion" if revise else "",
                        "active_objective": "Report evidence", "source_evidence": ["Report evidence"]}

            directory = Path(tmp) / "run"
            result = run_verified(directory, "Report evidence", worker, verify, max_rounds=3,
                                  reviewer=reviewer)
            self.assertEqual(calls, ["verify", "verify", "review", "verify", "review"])
            self.assertEqual(result["status"], "complete")
            self.assertTrue((directory / "review-2.json").is_file())

    def test_amendment_during_review_requires_both_checks_again(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            amendment = root / "amendment.md"
            count = 0

            def reviewer(prompt):
                nonlocal count
                count += 1
                if count == 1:
                    amendment.write_text("Also compare the control.")
                else:
                    self.assertIn("Also compare the control.", prompt)
                return {"decision": "accept", "reason": "Brief checked", "next_action": "",
                        "active_objective": "Report evidence", "source_evidence": ["Report evidence"]}

            directory = root / "run"
            result = run_verified(directory, "Report evidence", lambda *_: ("Candidate", "worker"),
                                  lambda _: (0, "Evidence passed"), max_rounds=2,
                                  amendment=amendment, reviewer=reviewer)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(count, 2)
            first_receipt = json.loads((directory / "verification-1.json").read_text())
            self.assertTrue(first_receipt["stale_brief"])

    def test_amended_brief_and_missing_artifact_require_execution(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            amendment = root / "amendment.md"
            calls = []

            def worker(prompt, session):
                calls.append((prompt, session))
                if len(calls) == 1:
                    (root / "toy.txt").write_text("valid")
                    amendment.write_text("Also produce the five-site baseline comparison.")
                else:
                    self.assertEqual(session, "same-session")
                    self.assertIn("five-site baseline comparison", prompt)
                    self.assertIn("comparison.txt is missing", prompt)
                    (root / "comparison.txt").write_text("baseline verified")
                return "Complete.", "same-session"

            def verify(brief):
                if "five-site" in brief.read_text() and not (root / "comparison.txt").exists():
                    return 1, "comparison.txt is missing"
                return 0, "Required artifacts verified"

            result = run_verified(root / "run", "Produce the toy case.", worker, verify,
                                  max_rounds=3, amendment=amendment)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(len(calls), 2)
            self.assertTrue((root / "comparison.txt").is_file())

    def test_repeated_completion_claim_never_overrides_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_verified(Path(tmp) / "run", "Produce evidence.",
                                  lambda *_: ("Complete.", "same-session"),
                                  lambda _: (1, "Required result is missing"), max_rounds=2)
            self.assertEqual(result["status"], "incomplete")
            self.assertEqual(result["rounds"], 2)

    def test_pass_against_stale_brief_cannot_complete(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            amendment = root / "amendment.md"
            count = 0

            def verify(brief):
                nonlocal count
                count += 1
                if count == 1:
                    amendment.write_text("The comparison must cover both inputs.")
                    return 0, "Old requirement passed"
                self.assertIn("both inputs", brief.read_text())
                return 1, "Second input missing"

            result = run_verified(root / "run", "Compare the first input.",
                                  lambda *_: ("Complete.", "same-session"), verify,
                                  max_rounds=2, amendment=amendment)
            self.assertEqual(result["status"], "incomplete")
            self.assertEqual(count, 2)


    def test_explicit_external_blocker_does_not_consume_more_turns(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_verified(Path(tmp) / "run", "Require a human decision.",
                                  lambda *_: ("Awaiting signoff.", "same-session"),
                                  lambda _: (3, "Required human interpretation is pending"), max_rounds=3)
            self.assertEqual(result["status"], "blocked")
            self.assertEqual(result["rounds"], 1)

    def test_amendment_reaches_worker_before_stopping_for_contract_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            amendment = root / "amendment.md"
            calls = []

            def worker(prompt, session):
                calls.append(session)
                if session is None:
                    amendment.write_text("Also collect the second dataset.")
                else:
                    self.assertIn("Also collect the second dataset.", prompt)
                    (root / "second-dataset.txt").write_text("available")
                return "", "worker"

            result = run_verified(root / "run", "Collect the first dataset.", worker,
                                  lambda _: (3, "Revised evidence contract needs approval"),
                                  max_rounds=3, amendment=amendment)
            self.assertEqual(calls, [None, "worker"])
            self.assertTrue((root / "second-dataset.txt").is_file())
            self.assertEqual(result["status"], "blocked")

    def test_resume_blocked_run_keeps_session_and_prior_receipt(self):
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = Path(tmp) / "run"
            run_verified(run_dir, "Produce evidence.", lambda *_: ("Waiting.", "worker"),
                         lambda _: (3, "Need approval"), max_rounds=2)
            receipt = (run_dir / "verification-1.json").read_bytes()

            def worker(prompt, session):
                self.assertEqual(session, "worker")
                self.assertIn("Need approval", prompt)
                return "Evidence produced.", session

            result = run_verified(run_dir, "Produce evidence.", worker,
                                  lambda _: (0, "Verified"), max_rounds=2, resume=True)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(result["rounds"], 2)
            self.assertEqual((run_dir / "verification-1.json").read_bytes(), receipt)
            self.assertTrue((run_dir / "result-1.json").exists())
