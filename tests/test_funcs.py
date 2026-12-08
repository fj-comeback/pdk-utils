import pytest

from pdk import retry, timed


def test_retry_success_after_failures():
    calls = {"n": 0}

    @retry(times=3)
    def flaky():
        calls["n"] += 1
        if calls["n"] < 3:
            raise ValueError("boom")
        return "ok"

    assert flaky() == "ok"
    assert calls["n"] == 3


def test_retry_exhaustion():
    @retry(times=2, delay=0.01)
    def always_fail():
        raise KeyError("bad")

    with pytest.raises(KeyError):
        always_fail()


def test_retry_only_catches_given_exceptions():
    @retry(times=3, exceptions=(ValueError,))
    def raises_type_error():
        raise TypeError("nope")

    with pytest.raises(TypeError):
        raises_type_error()


def test_timed_prints_and_returns(capsys):
    @timed
    def add(a, b):
        return a + b

    assert add(1, 2) == 3
    err = capsys.readouterr().err
    assert "add took" in err and "s" in err
