#!/usr/bin/env python3
"""Adapt QCA-Weave evidence reports to the research runner's exit codes."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def report_status(report):
    required = [check for check in report["checks"] if check["required"]]
    if not required:
        return 2
    states = {check["status"] for check in required}
    if "failed" in states and report["conclusion"] == "contradicted":
        return 1
    if states == {"passed"} and report["conclusion"] == "supported_within_declared_scope":
        return 0
    if states <= {"passed", "not_evaluated"} and report["conclusion"] == "unresolved":
        pending = {check["id"] for check in required if check["status"] == "not_evaluated"}
        reviews = {check["id"] for check in report.get("check_declarations", [])
                   if check["required"] and check["kind"] == "review"}
        if pending and pending == set(report["required_not_evaluated"]) and pending <= reviews:
            return 3
    return 2


def check_case(verifier, expected_task, run):
    expected = expected_task.read_bytes()
    if not (run / "task.json").is_file() or (run / "task.json").read_bytes() != expected:
        print(f"{run}: missing evidence or task.json differs from {expected_task}")
        return 1
    # The toolkit appends one report and prints its absolute Markdown path.
    result = subprocess.run([sys.executable, "-B", str(verifier), str(run)],
                            capture_output=True, text=True, timeout=60)
    if result.returncode not in (0, 1):
        raise ValueError(result.stderr.strip() or "QCA verifier failed")
    _, sep, path = result.stdout.strip().rpartition(": ")
    report_file = Path(path).resolve().with_name("checks.json")
    if not sep or not report_file.is_relative_to(run / "verification"):
        raise ValueError("QCA verifier did not return a report in this run")
    report = json.loads(report_file.read_text())
    print(result.stdout.strip())
    for check in report["checks"]:
        if check["required"] and check["status"] != "passed":
            print(f'{check["id"]}: {check["status"]} ({check["observed"]})')
    return report_status(report)


def contract_cases(path, digest):
    contract = json.loads(path.read_text())
    cases = contract["revisions"].get(digest)
    if cases is None:
        return None
    if not isinstance(cases, list) or not cases:
        raise ValueError("An approved revision must contain at least one required case")
    resolved = []
    for case in cases:
        if not isinstance(case, list) or len(case) != 2 or not all(isinstance(p, str) and p for p in case):
            raise ValueError("A case must give an expected task path and evidence directory")
        resolved.append(tuple((path.parent / item).resolve() for item in case))
    if len({run for _, run in resolved}) != len(resolved):
        raise ValueError("Evidence directories must be distinct within a revision")
    return (path.parent / contract["toolkit"]).resolve(), resolved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", type=Path)
    parser.add_argument("--toolkit", type=Path)
    parser.add_argument("--brief-sha256")
    parser.add_argument("--case", nargs=2, action="append",
                        metavar=("EXPECTED_TASK_JSON", "EVIDENCE_DIR"))
    parser.add_argument("brief", type=Path)
    args = parser.parse_args()
    if args.contract:
        if args.toolkit or args.case or args.brief_sha256:
            parser.error("--contract replaces --toolkit, --case, and --brief-sha256")
    elif not (args.toolkit and args.case and args.brief_sha256):
        parser.error("Supply --contract, or all of --toolkit, --case, and --brief-sha256")
    try:
        digest = hashlib.sha256(args.brief.read_bytes()).hexdigest()
        if args.contract:
            selection = contract_cases(args.contract.resolve(), digest)
        else:
            selection = (args.toolkit, args.case) if digest == args.brief_sha256 else None
        if selection is None:
            print(f"No approved evidence cases for active brief {digest}.")
            return 3
        toolkit, cases = selection
        verifier = (toolkit / "tools/evidence/verify.py").resolve(strict=True)
        statuses = [check_case(verifier, Path(task), Path(run).resolve()) for task, run in cases]
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as error:
        print(f"QCA verification unavailable: {error}", file=sys.stderr)
        return 2
    return next((code for code in (2, 1, 3) if code in statuses), 0)


if __name__ == "__main__":
    sys.exit(main())
