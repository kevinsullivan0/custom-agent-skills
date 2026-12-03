import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts.research_runner import ReviewError, codex_call, run

RUNNER = Path(__file__).resolve().parents[1] / "scripts/research_runner.py"


class LiveStatusTests(unittest.TestCase):
    def test_status_updates_before_codex_exits_and_terminal_updates_are_opt_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fake_codex = root / "codex"
            fake_codex.write_text("""#!/usr/bin/env python3
import json, os, sys, time
from pathlib import Path

def emit(event):
    print(json.dumps(event), flush=True)

assert "Run a check." in sys.stdin.read()
emit({"type": "thread.started", "thread_id": "worker-test"})
emit({"type": "item.started", "item": {"type": "command_execution", "command": "raw-test-command"}})
status_file = Path(os.environ["TEST_RUN_DIR"]) / "status.json"
deadline = time.monotonic() + 3
while time.monotonic() < deadline:
    if status_file.exists():
        status = json.loads(status_file.read_text())
        if status.get("activity") == "Worker started a command":
            assert status["state"] == "running"
            assert "raw-test-command" not in status_file.read_text()
            break
    time.sleep(0.02)
else:
    sys.exit("No live status before worker exit")
emit({"type": "item.completed", "item": {"type": "agent_message", "text": "I checked the sizes."}})
emit({"type": "turn.completed"})
""")
            fake_codex.chmod(0o755)
            request = root / "request.md"
            request.write_text("Run a check.\n")
            verifier = root / "verify"
            verifier.write_text("#!/bin/sh\nexit 0\n")
            verifier.chmod(0o755)
            for with_updates in (False, True):
                with self.subTest(with_updates=with_updates):
                    run_dir = root / f"run-{with_updates}"
                    command = [sys.executable, str(RUNNER), "--workspace", str(root),
                               "--run-dir", str(run_dir), "--source", str(request),
                               "--verify", str(verifier), "--max-rounds", "1"]
                    if with_updates:
                        command.append("--turn-updates")
                    env = dict(os.environ, PATH=str(root) + os.pathsep + os.environ["PATH"],
                               TEST_RUN_DIR=str(run_dir))
                    proc = subprocess.run(command, env=env, capture_output=True, text=True, timeout=10)
                    self.assertEqual(proc.returncode, 0, proc.stderr)
                    self.assertEqual("verifier exit 0" in proc.stderr, with_updates)
                    self.assertNotIn("raw-test-command", proc.stderr + proc.stdout)
                    status = json.loads((run_dir / "status.json").read_text())
                    self.assertEqual(status["state"], "complete")
                    self.assertEqual(status["latest_worker_message"], "I checked the sizes.")

    def test_failed_turn_cannot_submit_a_candidate_even_with_zero_process_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fake = root / "codex"
            fake.write_text("""#!/bin/sh
printf '%s\\n' '{"type":"thread.started","thread_id":"worker"}' \
  '{"type":"item.completed","item":{"type":"agent_message","text":"Looks done"}}' \
  '{"type":"turn.failed","error":{"message":"Interrupted"}}'
""")
            fake.chmod(0o755)
            with patch.dict(os.environ, PATH=str(root) + os.pathsep + os.environ["PATH"]):
                with self.assertRaisesRegex(ReviewError, "successful completion"):
                    codex_call(root, "Run a check")

    def test_review_loop_rejects_worker_session_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            def reviewer(_):
                return {"decision": "revise", "reason": "Try again", "next_action": "Finish",
                        "active_objective": "Deliver it", "source_evidence": ["Deliver it"]}

            with self.assertRaisesRegex(ReviewError, "expected session ID"):
                run(Path(tmp), "Deliver it",
                    lambda _, session: ("Submitted", "unexpected" if session else "worker"),
                    reviewer, max_rounds=2)

    def test_workspace_view_is_live_ignored_and_independent_of_resume(self):
        from scripts import research_runner

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            workspace = root / "worktree"
            subprocess.run(["git", "init", "-q", str(workspace)], check=True)
            control = root / "control"
            view = workspace / "experiments" / "memory" / ".run"
            source = root / "source.md"
            source.write_text("Run a check.")
            verifier = root / "verify"
            verifier.write_text("#!/bin/sh\necho 'Check passed'\n")
            verifier.chmod(0o755)
            args = ["runner", "--workspace", str(workspace), "--source", str(source),
                    "--run-dir", str(control), "--verify", str(verifier), "--review"]
            rounds = []

            def fake_codex(workspace, prompt, session=None, review=False, on_event=None, **settings):
                if review:
                    return {"decision": "accept" if len(rounds) == 2 else "revise",
                            "reason": "Checked the evidence.", "next_action": "Repeat comparison.",
                            "active_objective": "Run a check.", "source_evidence": ["Run a check."]}
                rounds.append(session)
                if session:
                    self.assertIn("Repeat comparison.", prompt)
                    self.assertNotIn("tampered", prompt)
                on_event({"type": "item.started", "item": {"type": "command_execution",
                                                           "command": "private-command"}})
                snapshot = (view / "status.json").read_text()
                self.assertEqual(json.loads(snapshot)["activity"], "Worker started a command")
                self.assertNotIn("private-command", snapshot)
                return "Comparison ready.", "worker"

            def launch(arguments):
                with patch.object(sys, "argv", arguments), patch.object(
                        research_runner, "codex_call", side_effect=fake_codex):
                    return research_runner.main()

            self.assertEqual(launch(args + ["--max-rounds", "1", "--status-dir",
                                            str(view.relative_to(workspace))]), 2)
            expected = {"verification-1.json", "review-1.json", "result.json", "status.json"}
            self.assertEqual({f.name for f in view.iterdir()}, expected | {".gitignore"})
            for name in expected:
                self.assertEqual((view / name).read_bytes(), (control / name).read_bytes())
            status = subprocess.check_output(["git", "-C", str(workspace), "status",
                                              "--porcelain", "--untracked-files=all"], text=True)
            self.assertEqual(status, "")
            other = args.copy()
            other[other.index(str(control))] = str(root / "other-control")
            self.assertEqual(launch(other + ["--max-rounds", "1", "--status-dir", str(view)]), 1)
            self.assertFalse((root / "other-control").exists())

            (view / "review-1.json").write_text("tampered")
            (view / "pause.request").touch()
            unrelated = root / "unrelated"
            unrelated.write_text("original")
            (view / "verification-1.json").unlink()
            (view / "verification-1.json").symlink_to(unrelated)
            self.assertEqual(launch(args + ["--max-rounds", "2", "--resume"]), 0)
            self.assertEqual(rounds, [None, "worker"])
            self.assertEqual(unrelated.read_text(), "original")
            self.assertFalse((view / "verification-1.json").is_symlink())
            for name in expected | {"review-2.json", "verification-2.json"}:
                self.assertEqual((view / name).read_bytes(), (control / name).read_bytes())
