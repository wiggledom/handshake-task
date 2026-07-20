"""Verifier for the log-report task.

Grades the *real outcome* by parsing /app/report.json and checking the exact
summary values for the shipped /app/access.log. There is exactly one test per
success criterion in instruction.md, and each test names the criterion it
covers.

Ground truth for the shipped access.log (6 non-empty lines):
    IPs:   192.168.0.1, 192.168.0.2, 10.0.0.5             -> 3 unique
    paths: /index.html x3, /about.html x2, /api/login x1  -> top = /index.html
"""

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Expected values derived from the fixed /app/access.log shipped in the image.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    """Read and JSON-parse /app/report.json."""
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json_object():
    """Success criterion 1: /app/report.json exists and is a single valid JSON object."""
    assert REPORT_PATH.exists(), f"no report at {REPORT_PATH}"
    data = _load_report()  # raises (test fails) if the contents are not valid JSON
    assert isinstance(data, dict), f"report must be a JSON object, got {type(data).__name__}"


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty log lines."""
    report = _load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, got {report.get('total_requests')!r}"
    )


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs."""
    report = _load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, got {report.get('unique_ips')!r}"
    )


def test_top_path():
    """Success criterion 4: top_path equals the most frequently requested path."""
    report = _load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, got {report.get('top_path')!r}"
    )
