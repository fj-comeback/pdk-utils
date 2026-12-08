"""函数工具：装饰器。"""

from __future__ import annotations

import functools
import sys
import time
from typing import Any, Callable, TypeVar

F = TypeVar("F", bound=Callable[..., Any])


def retry(
    times: int = 3,
    delay: float = 0.0,
    exceptions: tuple = (Exception,),
) -> Callable[[F], F]:
    """重试装饰器：失败后最多重试到 times 次总尝试，每次间隔 delay 秒。

    >>> @retry(times=3, delay=0.1)
    ... def call_flaky_api(): ...
    """
    if times < 1:
        raise ValueError("times must be >= 1")

    def decorator(fn: F) -> F:
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            last_exc: BaseException | None = None
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except exceptions as exc:
                    last_exc = exc
                    if attempt < times and delay > 0:
                        time.sleep(delay)
            assert last_exc is not None
            raise last_exc

        return wrapper  # type: ignore[return-value]

    return decorator


def timed(fn: F) -> F:
    """计时装饰器：函数结束时把耗时打印到 stderr。

    >>> @timed
    ... def slow_function(): ...
    """

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            print(f"{fn.__name__} took {elapsed:.4f}s", file=sys.stderr)

    return wrapper  # type: ignore[return-value]
