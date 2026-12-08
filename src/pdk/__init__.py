"""pdk - Python 开发工具包，常用工具函数集。"""

from .strings import camel_to_snake, snake_to_camel, slugify, truncate
from .iterables import chunk, flatten, dedupe
from .files import ensure_dir, read_text, write_text, safe_filename
from .funcs import retry, timed

__version__ = "0.1.1"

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
    # files
    "ensure_dir",
    "read_text",
    "write_text",
    "safe_filename",
    # funcs
    "retry",
    "timed",
]
