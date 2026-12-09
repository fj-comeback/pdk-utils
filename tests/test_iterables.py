import pytest

from pdk import chunk, flatten, dedupe, window, partition


def test_chunk():
    assert list(chunk(range(7), 3)) == [(0, 1, 2), (3, 4, 5), (6,)]
    assert list(chunk([], 3)) == []
    assert list(chunk([1], 5)) == [(1,)]
    with pytest.raises(ValueError):
        list(chunk([1, 2], 0))


def test_flatten():
    assert flatten([[1, 2], [3, [4]], 5]) == [1, 2, 3, [4], 5]
    assert flatten([1, 2]) == [1, 2]
    assert flatten([]) == []


def test_dedupe():
    assert list(dedupe([1, 2, 1, 3, 2])) == [1, 2, 3]
    assert list(dedupe(["a", "A", "b"], key=str.lower)) == ["a", "b"]
    assert list(dedupe([])) == []


def test_window():
    assert list(window([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)]
    assert list(window([1, 2, 3], 3)) == [(1, 2, 3)]
    assert list(window([1, 2], 3)) == []
    assert list(window([], 1)) == []
    with pytest.raises(ValueError):
        list(window([1, 2], 0))


def test_partition():
    assert partition(lambda x: x > 0, [-1, 2, 3, -4]) == ([2, 3], [-1, -4])
    assert partition(lambda x: x, []) == ([], [])
    assert partition(str.isupper, ["a", "B", "c"]) == (["B"], ["a", "c"])
