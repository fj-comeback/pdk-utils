import pytest

from pdk import deep_get, invert, deep_merge


def test_deep_get():
    assert deep_get({"a": {"b": {"c": 1}}}, "a.b.c") == 1
    assert deep_get({"a": 1}, "a.b.c") is None
    assert deep_get({"a": 1}, "a.b.c", default="N/A") == "N/A"
    assert deep_get({}, "") is None
    assert deep_get({"a": {"b": 2}}, "a:b", sep=":") == 2


def test_invert():
    assert invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}
    assert invert({}) == {}
    assert invert({"a": 1, "b": 1}) == {1: "b"}


def test_deep_merge():
    assert deep_merge({"a": {"x": 1}}, {"a": {"y": 2}, "b": 3}) == {
        "a": {"x": 1, "y": 2},
        "b": 3,
    }
    assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}
    assert deep_merge({}, {"a": 1}) == {"a": 1}
    # 不修改原字典
    base = {"a": {"x": 1}}
    deep_merge(base, {"a": {"y": 2}})
    assert base == {"a": {"x": 1}}
