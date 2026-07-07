import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"

    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError:
        raise AssertionError("report.json is not valid JSON")


def test_report_schema():
    report = load_report()

    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_request_counts():
    report = load_report()

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3


def test_top_path():
    report = load_report()

    assert report["top_path"] == "/index.html"