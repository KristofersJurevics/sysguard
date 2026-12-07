import pytest

from sysguard.checks import evaluate_memory


def test_evaluate_memory_flags_critical_when_available_below_critical_threshold():
    finding = evaluate_memory({"MemTotal": 1000, "MemAvailable": 50})
    assert finding.check == "memory"
    assert finding.severity == "critical"
    assert "5.0%" in finding.message


def test_evaluate_memory_flags_warning_and_ok():
    warn = evaluate_memory({"MemTotal": 1000, "MemAvailable": 150})
    ok = evaluate_memory({"MemTotal": 1000, "MemAvailable": 500})
    assert warn.severity == "warning"
    assert ok.severity == "ok"


@pytest.mark.parametrize("meminfo", [
    {"MemTotal": 1000, "MemAvailable": -1},
    {"MemTotal": -1000, "MemAvailable": 50},
    {"MemTotal": 1000, "MemAvailable": 5000},
    {"MemTotal": 0, "MemAvailable": 0},
    {"MemAvailable": 50},
    {"MemTotal": 1000},
])
def test_invalid_memory_is_unknown_without_numeric_verdict(meminfo):
    finding = evaluate_memory(meminfo)
    assert finding.severity == "unknown"
    assert "invalid" in finding.message
    assert "available_percent" not in finding.detail
    assert "%" not in finding.message


@pytest.mark.parametrize(("available", "severity", "percent"), [(0, "critical", 0.0), (1000, "ok", 100.0)])
def test_valid_memory_boundary_percentages(available, severity, percent):
    finding = evaluate_memory({"MemTotal": 1000, "MemAvailable": available})
    assert finding.severity == severity
    assert finding.detail["available_percent"] == percent
