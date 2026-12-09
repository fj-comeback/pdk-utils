"""pdk - Python 开发工具包，常用工具函数集。"""

from .strings import camel_to_snake, snake_to_camel, slugify, truncate
from .iterables import chunk, flatten, dedupe, window, partition
from .files import ensure_dir, read_text, write_text, safe_filename
from .funcs import retry, timed
from .dicts import deep_get, invert, deep_merge
from .times import parse_duration, humanize_duration, utc_now_iso

__version__ = "0.3.1"

__all__ = [
    # strings
    "camel_to_snake",
    "snake_to_camel",
    "slugify",
    "truncate",
    # iterables
    "chunk",
    "flatten",
    "dedupe",
    "window",
    "partition",
    # files
    "ensure_dir",
    "read_text",
    "write_text",
    "safe_filename",
    # funcs
    "retry",
    "timed",
    # dicts
    "deep_get",
    "invert",
    "deep_merge",
    # times
    "parse_duration",
    "humanize_duration",
    "utc_now_iso",
]
