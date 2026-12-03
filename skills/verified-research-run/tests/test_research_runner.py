import tempfile
import unittest
from pathlib import Path
from scripts.research_runner import run, ReviewError


def assessment(decision, reason, next_action, source="goal"):
    return {"decision": decision, "reason": reason, "next_action": next_action,
            "active_objective": "the user objective", "source_evidence": [source]}


class RunnerTests(unittest.TestCase):
    def test_rejection_resumes_worker_with_full_sources_and_review(self):
        calls = []
        sources = "ORIGINAL GOAL\nLATER DIRECTION"
        next_actions = ("finish full goal", "verify revised evidence", "")

        def worker(prompt, session):
            calls.append((prompt, session))
            artifact.write_text(f"revision {len(calls)}")
            return "Ready for review.", "worker-session"

        def reviewer(prompt):
            self.assertIn(sources, prompt)
            self.assertIn("# Draft prompts around intent", prompt)
            self.assertIn("write next_action as a worker handoff", prompt)
            self.assertEqual(artifact.read_text(), f"revision {len(calls)}")
            next_action = next_actions[len(calls) - 1]
            return assessment("revise" if next_action else "accept", "scope", next_action, source="GOAL")

        with tempfile.TemporaryDirectory() as d:
            artifact = Path(d) / "artifact.txt"
            result = run(Path(d), sources, worker, reviewer, max_rounds=3)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(result["rounds"], 3)
            self.assertEqual([session for _, session in calls], [None, "worker-session", "worker-session"])
            for (prompt, _), next_action in zip(calls[1:], next_actions[:2]):
                self.assertIn(sources, prompt)
                self.assertIn(next_action, prompt)

    def test_review_failure_is_not_completion(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ReviewError):
                run(Path(d), "goal", lambda *_: ("done", "id"), lambda _: {"decision": "accept"}, max_rounds=1)

    def test_limit_is_incomplete_not_success(self):
        with tempfile.TemporaryDirectory() as d:
            result = run(Path(d), "goal", lambda *_: ("partial", "id"), lambda _: assessment("revise", "missing", "continue"), max_rounds=1)
            self.assertEqual(result["status"], "incomplete")

    def test_repeated_revisions_stop_at_default_cap(self):
        with tempfile.TemporaryDirectory() as d:
            result = run(Path(d), "goal", lambda *_: ("partial", "id"),
                         lambda _: assessment("revise", "missing", "continue"))
            self.assertEqual(result["status"], "incomplete")
            self.assertEqual(result["rounds"], 5)

    def test_reviewer_receives_complete_response(self):
        full = "x" * 10000 + "THE END"
        def review(prompt):
            self.assertIn(full, prompt)
            return assessment("accept", "done", "")
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run(Path(d), "goal", lambda *_: (full, "id"), review, max_rounds=1)["status"], "complete")

    def test_same_reported_session_cannot_review_worker(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(ReviewError, "same session"):
                run(Path(d), "goal", lambda *_: ("done", "same"),
                    lambda _: {**assessment("accept", "done", ""), "_reviewer_session": "same"},
                    max_rounds=1)

    def test_review_must_identify_active_objective_and_source(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ReviewError):
                run(Path(d), "new objective", lambda *_: ("answer", "worker"),
                    lambda _: {"decision": "accept", "reason": "done", "next_action": ""},
                    max_rounds=1)

    def test_review_cannot_cite_text_missing_from_sources(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(ReviewError, "source"):
                run(Path(d), "actual user request", lambda *_: ("done", "worker"),
                    lambda _: assessment("accept", "done", "", source="made up"),
                    max_rounds=1)


if __name__ == "__main__":
    unittest.main()
