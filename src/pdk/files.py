"""文件工具。"""

from __future__ import annotations

import re
from pathlib import Path

_INVALID_FN_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def ensure_dir(path: str | Path) -> Path:
    """确保目录存在（含父目录），返回该目录的 Path 对象。"""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def read_text(path: str | Path, encoding: str = "utf-8") -> str:
    """读取整个文本文件内容。"""
    return Path(path).read_text(encoding=encoding)


def write_text(
    path: str | Path, text: str, encoding: str = "utf-8"
) -> Path:
    """写入文本文件；父目录不存在时自动创建。返回文件 Path 对象。"""
    p = Path(path)
    if p.parent:
        ensure_dir(p.parent)
    p.write_text(text, encoding=encoding)
    return p


def safe_filename(name: str) -> str:
    """清理成合法的跨平台文件名（替换 Windows 非法字符，去掉结尾的点和空格）。

    >>> safe_filename('报告<2026>|"最终版".txt')
    '报告_2026___最终版_.txt'
    """
    cleaned = _INVALID_FN_CHARS.sub("_", name.strip())
    cleaned = cleaned.rstrip(" .")
    return cleaned or "unnamed"
