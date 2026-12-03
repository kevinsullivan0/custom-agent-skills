import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from uuid import uuid4


RUNNER = Path(__file__).resolve().parents[1] / "scripts/research_runner.py"


class ModelSettingsTests(unittest.TestCase):
    def test_parent_defaults_and_role_overrides_reach_codex(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            thread_id = str(uuid4())
            codex_home = root / "codex-home"
            log_dir = codex_home / "sessions/2026/11/21"
            log_dir.mkdir(parents=True)
            context = [
                {"type": "turn_context", "payload": {"model": "older-model", "effort": "low"}},
                {"type": "turn_context", "payload": {"model": "parent-model", "effort": "high"}},
            ]
            (log_dir / f"rollout-test-{thread_id}.jsonl").write_text(
                "\n".join(map(json.dumps, context)) + "\n" + '{"type":"turn_context"'
            )

            request = root / "request.md"
            request.write_text("Run a check.\n")
            verifier = root / "verify"
            verifier.write_text("#!/bin/sh\ntest -f ready\n")
            verifier.chmod(0o755)
            fake_codex = root / "codex"
            fake_codex.write_text("""#!/usr/bin/env python3
import json, os, sys
from pathlib import Path

assert "Run a check." in sys.stdin.read()
argv = sys.argv[1:]
assert argv[:2] == ["--no-daemon", "exec"]
review = "--output-schema" in argv
role = "reviewer" if review else "worker"
model = argv[argv.index("--model") + 1]
config = argv[argv.index("-c") + 1]
assert config.startswith("model_reasoning_effort=")
effort = json.loads(config.split("=", 1)[1])
assert (model, effort) == tuple(json.loads(os.environ[role]))
workspace = Path(argv[argv.index("--cd") + 1])
if review:
    message = json.dumps({"decision": "accept", "reason": "Checked", "next_action": "",
                          "active_objective": "Run a check.", "source_evidence": ["Run a check."]})
else:
    if "resume" in argv:
        assert argv[argv.index("resume") + 1] == "worker"
        (workspace / "ready").touch()
    message = "Current result."
print(json.dumps({"type": "thread.started", "thread_id": role}))
print(json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": message}}))
print(json.dumps({"type": "turn.completed"}))
""")
            fake_codex.chmod(0o755)
            for override in (False, True):
                with self.subTest(override=override):
                    workspace = root / f"workspace-{override}"
                    workspace.mkdir()
                    directory = root / f"run-{override}"
                    worker = ["worker-model", "low"] if override else ["parent-model", "high"]
                    reviewer = ["reviewer-model", "medium"] if override else ["parent-model", "high"]
                    env = dict(os.environ, PATH=str(root) + os.pathsep + os.environ["PATH"],
                               CODEX_HOME=str(codex_home), CODEX_THREAD_ID=thread_id, HC_TERMINAL_ID="test",
                               worker=json.dumps(worker), reviewer=json.dumps(reviewer))
                    command = [sys.executable, str(RUNNER), "--workspace", str(workspace),
                               "--run-dir", str(directory), "--source", str(request),
                               "--verify", str(verifier), "--review", "--max-rounds", "2"]
                    if override:
                        command += ["--worker-model", worker[0], "--worker-effort", worker[1],
                                    "--reviewer-model", reviewer[0], "--reviewer-effort", reviewer[1]]
                    proc = subprocess.run(command, env=env, capture_output=True, text=True, timeout=10)
                    self.assertEqual(proc.returncode, 0, proc.stderr)
                    self.assertEqual(json.loads(proc.stdout)["rounds"], 2)
                    snapshot = json.loads((directory / "status.json").read_text())
                    self.assertEqual(snapshot["models"]["worker"], dict(model=worker[0], effort=worker[1]))
                    self.assertEqual(snapshot["models"]["reviewer"], dict(model=reviewer[0], effort=reviewer[1]))
