"""Reads junit.xml and writes test-report.json with the actual test results."""
import json
import os
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

JUNIT = "junit.xml"
OUTPUT = "test-report.json"


def parse_tests(path):
    tests = []
    if not os.path.exists(path):
        return tests
    for tc in ET.parse(path).getroot().iter("testcase"):
        bad = tc.find("failure")
        if bad is None:
            bad = tc.find("error")
        if bad is not None:
            tests.append({
                "name": tc.get("name"),
                "result": "failed",
                "failure_message": (bad.get("message") or bad.text or "").strip(),
            })
        elif tc.find("skipped") is not None:
            tests.append({"name": tc.get("name"), "result": "skipped"})
        else:
            tests.append({"name": tc.get("name"), "result": "passed"})
    return tests


def main():
    tests = parse_tests(JUNIT)
    passed = sum(t["result"] == "passed" for t in tests)
    failed = sum(t["result"] == "failed" for t in tests)

    report = {
        "job_name": os.environ.get("JOB_NAME", "local"),
        "build_number": os.environ.get("BUILD_NUMBER", "local"),
        "agent_name": os.environ.get("NODE_NAME", "local"),
        "commit_sha": os.environ.get("GIT_COMMIT", "local"),
        "branch": os.environ.get("GIT_BRANCH", "local"),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tests": tests,
        "total": len(tests),
        "passed": passed,
        "failed": failed,
        "overall_status": "passed" if tests and failed == 0 else "failed",
    }

    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"Report written to {OUTPUT}: {passed} passed, {failed} failed")


if __name__ == "__main__":
    main()