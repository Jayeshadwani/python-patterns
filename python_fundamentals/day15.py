import functools
import time


def make_counter():
    """Returns a function that returns 1,2,3.. on successive calss. Each counter is independent."""
    count = 0

    def inc():
        nonlocal count
        count += 1
        return count

    return inc


def timed(func):
    """Calls through to the function and returns its result. Sets wrapper.last_duration (none before the first call). Preserves name and docstring"""

    @functools.wraps(func)  # keep functions __name__ and __doc__
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            wrapper.last_duration = time.perf_counter() - start

    return wrapper


def retry(times=3):
    """Retries the function on any Exception, up to times call total.
    Raises the last error if all fail. times < 1 raises ValueError."""

    if times < 1:
        raise ValueError("Times should be atleast 1")

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last = e
            raise last

        return wrapper

    return decorator
