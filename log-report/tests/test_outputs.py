import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_total_requests():
    """Success criterion 1: report.json contains the total number of requests under 'total_requests'."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: report.json contains the count of unique IP addresses under 'unique_ips'."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: report.json contains the most frequently accessed path under 'top_path'."""
    report = load_report()
    assert report["top_path"] == "/index.html"