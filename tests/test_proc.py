import pytest

from sysguard.proc import parse_meminfo


def test_parse_meminfo_reads_numeric_fields_and_ignores_garbage():
    text = "MemTotal:        8000000 kB\nMemAvailable:    1000000 kB\nHugePages_Total: 0\nBogus: not-a-number\n\n"
    assert parse_meminfo(text) == {"MemTotal": 8000000, "MemAvailable": 1000000, "HugePages_Total": 0}


@pytest.mark.parametrize("field", ["MemTotal", "MemAvailable", "SwapTotal", "SwapFree"])
def test_parse_meminfo_discards_negative_values(field):
    assert field not in parse_meminfo(f"{field}: -1 kB\n")
