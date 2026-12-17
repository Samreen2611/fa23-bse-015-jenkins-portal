"""Sends the generated test-report.json to the local report receiver."""
import json
import os
import sys
import urllib.request

REPORT_FILE = "test-report.json"
RECEIVER_URL = os.environ.get("RECEIVER_URL", "http://host.docker.internal:5001/report")


def main():
    with open(REPORT_FILE, "r", encoding="utf-8") as f:
        report = json.load(f)

    req = urllib.request.Request(
        RECEIVER_URL,
        data=json.dumps(report).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        print("Receiver replied:", resp.status)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("Could not deliver report:", exc)
        sys.exit(1)