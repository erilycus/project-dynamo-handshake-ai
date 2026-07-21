import json
from pathlib import Path


REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json not found"
    return json.loads(REPORT.read_text())


def test_total_requests():
    """Success criterion 2."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Success criterion 4."""
    assert load_report()["top_path"] == "/index.html"