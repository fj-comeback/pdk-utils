"""时间与时长工具。"""

from __future__ import annotations

import re
from datetime import datetime, timezone

_DURATION_RE = re.compile(r"(\d+(?:\.\d+)?)\s*([smhdw])", re.IGNORECASE)
_UNITS = {"s": 1, "m": 60, "h": 3600, "d": 86400, "w": 604800}


def parse_duration(text: str) -> float:
    """把 "1h30m"、"90s"、"2d" 之类的时长字符串解析成秒数。

    >>> parse_duration("1h30m")
    5400.0
    >>> parse_duration("90s")
    90.0
    """
    text = text.strip().replace("，", "")
    matches = _DURATION_RE.findall(text)
    if not matches:
        raise ValueError(f"invalid duration: {text!r}")
    total = 0.0
    consumed = "".join(f"{num}{unit}" for num, unit in matches)
    if consumed != text.replace(" ", ""):
        raise ValueError(f"invalid duration: {text!r}")
    for num, unit in matches:
        total += float(num) * _UNITS[unit.lower()]
    return total


def humanize_duration(seconds: float) -> str:
    """把秒数转成人类可读的时长（自动选择单位，最多保留两位小数）。

    >>> humanize_duration(5400)
    '1.5h'
    >>> humanize_duration(90)
    '1.5m'
    >>> humanize_duration(59)
    '59s'
    """
    if seconds < 0:
        raise ValueError("seconds must be >= 0")
    units = [("w", 604800), ("d", 86400), ("h", 3600), ("m", 60), ("s", 1)]
    for suffix, size in units:
        if seconds >= size or suffix == "s":
            value = seconds / size
            text = f"{value:.2f}".rstrip("0").rstrip(".")
            return f"{text}{suffix}"
    return "0s"  # pragma: no cover


def utc_now_iso() -> str:
    """当前 UTC 时间的 ISO 8601 字符串（秒精度，带 Z 后缀）。

    >>> utc_now_iso()
    '2026-01-01T00:00:00Z'
    """
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
