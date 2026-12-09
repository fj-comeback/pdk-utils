"""字典工具。"""

from __future__ import annotations

from typing import Any, Mapping


def deep_get(
    data: Mapping[str, Any], path: str, default: Any = None, sep: str = "."
) -> Any:
    """按 "a.b.c" 形式的路径安全取嵌套值，任一层缺失或不可继续索引时返回 default。

    >>> deep_get({"a": {"b": {"c": 1}}}, "a.b.c")
    1
    >>> deep_get({"a": 1}, "a.b.c", default="N/A")
    'N/A'
    """
    current: Any = data
    for key in path.split(sep):
        if not isinstance(current, Mapping) or key not in current:
            return default
        current = current[key]
    return current


def invert(d: Mapping[Any, Any]) -> dict[Any, Any]:
    """交换键值生成新字典（值需可哈希，重复值时后出现的覆盖先出现的）。

    >>> invert({"a": 1, "b": 2})
    {1: 'a', 2: 'b'}
    """
    return {v: k for k, v in d.items()}


def deep_merge(base: dict, override: dict) -> dict:
    """递归合并两个字典并返回新字典，override 优先；非字典值直接覆盖。

    >>> deep_merge({"a": {"x": 1}}, {"a": {"y": 2}, "b": 3})
    {'a': {'x': 1, 'y': 2}, 'b': 3}
    """
    result = dict(base)
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result
