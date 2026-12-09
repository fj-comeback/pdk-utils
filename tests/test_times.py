from datetime import datetime, timedelta, timezone

import pytest

from pdk import parse_duration, humanize_duration, utc_now_iso


def test_parse_duration():
    assert parse_duration("1h30m") == 5400.0
    assert parse_duration("90s") == 90.0
    assert parse_duration("2d") == 172800.0
    assert parse_duration("1w") == 604800.0
    assert parse_duration("1.5h") == 5400.0
    assert parse_duration("1h 30m") == 5400.0
    with pytest.raises(ValueError):
        parse_duration("abc")
    with pytest.raises(ValueError):
        parse_duration("10x")


def test_humanize_duration():
    assert humanize_duration(5400) == "1.5h"
    assert humanize_duration(90) == "1.5m"
    assert humanize_duration(59) == "59s"
    assert humanize_duration(86400) == "1d"
    assert humanize_duration(604800) == "1w"
    assert humanize_duration(0) == "0s"
    with pytest.raises(ValueError):
        humanize_duration(-1)


def test_utc_now_iso():
    now = utc_now_iso()
    parsed = datetime.strptime(now, "%Y-%m-%dT%H:%M:%SZ").replace(
        tzinfo=timezone.utc
    )
    delta = datetime.now(timezone.utc) - parsed
    assert abs(delta) < timedelta(seconds=5)
