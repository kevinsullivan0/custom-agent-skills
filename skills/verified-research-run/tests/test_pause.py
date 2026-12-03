import json
import tempfile
import unittest
from pathlib import Path

from scripts.research_runner import ReviewError, run_verified


class PauseTests(unittest.TestCase):
    def test_pause_checkpoints_round_and_resume_keeps_worker_and_feedback(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "run"
            signal = directory / "pause.request"
            calls = []

            def worker(prompt, session):
                calls.append(session)
                if session is None:
                    signal.touch()
                else:
                    self.assertIn("Add the missing comparison", prompt)
                return "Submission ready.", "worker"

            def reviewer(_):
                return {
                    "decision": "revise" if len(calls) == 1 else "accept",
                    "reason": "Inspected the output.",
                    "next_action": "Add the missing comparison" if len(calls) == 1 else "",
                    "active_objective": "Compare both cases",
                    "source_evidence": ["Compare both cases"],
                }

            def launch(*, resume=False):
                return run_verified(directory, "Compare both cases", worker,
                                    lambda _: (0, "Mechanical check passed"), max_rounds=2,
                                    reviewer=reviewer, resume=resume)

            paused = launch()
            self.assertEqual(paused["status"], "paused")
            self.assertEqual(calls, [None])
            self.assertEqual(json.loads((directory / "result.json").read_text()), paused)
            receipt = (directory / "verification-1.json").read_bytes()
            self.assertTrue((directory / "review-1.json").is_file())
            with self.assertRaisesRegex(ReviewError, "pause.request"):
                launch(resume=True)
            self.assertEqual(calls, [None])
            signal.unlink()
            result = launch(resume=True)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(calls, [None, "worker"])
            self.assertEqual((directory / "verification-1.json").read_bytes(), receipt)
