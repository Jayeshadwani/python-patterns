import asyncio
import time

from day19 import (
    fetch_all_threaded,
    fetch_all_async,
    locked_counter,
    square_all_parallel,
)


def slow_double(x):
    time.sleep(0.05)
    return x * 2


if __name__ == "__main__":
    expected = [0, 2, 4, 6, 8, 10, 12, 14]
    start = time.perf_counter()
    assert fetch_all_threaded(slow_double, list(range(8))) == expected
    assert time.perf_counter() - start < 0.3

    start = time.perf_counter()
    assert asyncio.run(fetch_all_async(list(range(8)))) == expected
    assert time.perf_counter() - start < 0.3
    assert asyncio.run(fetch_all_async([])) == []

    assert locked_counter(4, 10000) == 40000
    assert square_all_parallel([1, 2, 3, 4]) == [1, 4, 9, 16]
    assert square_all_parallel([]) == []
