import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.qca_evidence_gate import report_status, contract_cases


class QcaGateTests(unittest.TestCase):
    def test_human_review_is_a_blocker_only_when_mechanical_checks_pass(self):
        checks = [
            {"required": True, "id": "execution", "status": "passed"},
            {"required": True, "id": "human", "status": "not_evaluated"},
        ]
        report = {"conclusion": "unresolved", "checks": checks, "required_not_evaluated": ["human"],
                  "check_declarations": [{"id": "human", "kind": "review", "required": True}]}
        self.assertEqual(report_status(report), 3)
        checks[0]["status"] = "failed"
        report["conclusion"] = "contradicted"
        self.assertEqual(report_status(report), 1)

    def test_unknown_or_empty_report_cannot_pass(self):
        self.assertEqual(report_status({"conclusion": "supported_within_declared_scope", "checks": []}), 2)

    def test_contract_selects_cases_for_exact_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "contract.json"
            digests = [hashlib.sha256(text).hexdigest() for text in (b"original", b"corrected")]
            path.write_text(json.dumps({"toolkit": "toolkit", "revisions": {
                digests[0]: [["first.json", "first"]],
                digests[1]: [["first.json", "first"], ["second.json", "second"]],
            }}))
            self.assertEqual(len(contract_cases(path, digests[0])[1]), 1)
            self.assertEqual(len(contract_cases(path, digests[1])[1]), 2)
            self.assertIsNone(contract_cases(path, "unknown"))
