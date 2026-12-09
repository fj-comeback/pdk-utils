"""可迭代对象工具。"""

from __future__ import annotations

from itertools import islice
from typing import Any, Callable, Hashable, Iterable, Iterator, List, Tuple


def window(iterable: Iterable[Any], size: int) -> Iterator[Tuple[Any, ...]]:
    """滑动窗口：产出所有长度为 size 的连续窗口。

    >>> list(window([1, 2, 3, 4], 2))
    [(1, 2), (2, 3), (3, 4)]
    """
    if size <= 0:
        raise ValueError("size must be a positive integer")
    it = iter(iterable)
    current = tuple(islice(it, size))
    if len(current) < size:
        return
    yield current
    for item in it:
        current = current[1:] + (item,)
        yield current


def partition(
    predicate: Callable[[Any], bool], iterable: Iterable[Any]
) -> Tuple[List[Any], List[Any]]:
    """按谓词把元素分成两组，返回 (满足, 不满足)。

    >>> partition(lambda x: x > 0, [-1, 2, 3, -4])
    ([2, 3], [-1, -4])
    """
    yes: List[Any] = []
    no: List[Any] = []
    for item in iterable:
        (yes if predicate(item) else no).append(item)
    return yes, no


def chunk(iterable: Iterable[Any], size: int) -> Iterator[Tuple[Any, ...]]:
    """把可迭代对象按固定大小分块，最后一块可能不足 size。

    >>> list(chunk(range(7), 3))
    [(0, 1, 2), (3, 4, 5), (6,)]
    """
    if size <= 0:
        raise ValueError("size must be a positive integer")
    it = iter(iterable)
    while True:
        group = tuple(islice(it, size))
        if not group:
            return
        yield group


def flatten(nested: Iterable[Any]) -> List[Any]:
    """只展平一层：列表/元组/集合中的可迭代元素被展开，其余元素原样保留。

    >>> flatten([[1, 2], [3, [4]], 5])
    [1, 2, 3, [4], 5]
    """
    return [
        x
        for item in nested
        for x in (item if isinstance(item, (list, tuple, set)) else (item,))
    ]


def dedupe(
    iterable: Iterable[Any], key: Callable[[Any], Hashable] | None = None
) -> Iterator[Any]:
    """按出现顺序去重，可选 key 指定判等依据。

    >>> list(dedupe([1, 2, 1, 3, 2]))
    [1, 2, 3]
    >>> list(dedupe(["a", "A", "b"], key=str.lower))
    ['a', 'b']
    """
    seen = set()
    for item in iterable:
        k = item if key is None else key(item)
        if k not in seen:
            seen.add(k)
            yield item
