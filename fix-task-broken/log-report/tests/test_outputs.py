import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    return json.loads(REPORT.read_text())


def compute_expected():
    total_requests = 0
    unique_ips = set()
    path_counts = {}

    with open("/app/access.log", "r") as f:
        for line in f:
            parts = line.split()

            if len(parts) < 7:
                continue

            ip = parts[0]
            path = parts[6]

            total_requests += 1
            unique_ips.add(ip)
            path_counts[path] = path_counts.get(path, 0) + 1

    top_path = max(path_counts, key=path_counts.get)

    return {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
    }


def test_report_exists():
    """Success Criterion 1: report.json exists."""
    assert REPORT.exists()


def test_report_is_valid_json():
    """Success Criterion 2: report.json is valid JSON."""
    report = load_report()
    assert isinstance(report, dict)


def test_required_keys():
    """Success Criterion 3: report.json contains the required keys."""
    report = load_report()

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_correct_values():
    """Success Criterion 4: report.json contains correct values."""
    report = load_report()
    expected = compute_expected()

    assert report == expected
