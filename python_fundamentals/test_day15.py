import time
import math
from day15 import make_counter, timed, retry

c1, c2 = make_counter(), make_counter()

assert (c1(), c1(), c1()) == (1, 2, 3)
assert (c2(), c2(), c2()) == (1, 2, 3)


@timed
def slow(x):
    """Slow doubling"""
    time.sleep(0.02)
    return x * 2


assert slow(4) == 8 and 0.02 < slow.last_duration < 1.0
assert slow.__name__ == "slow" and slow.__doc__ == "Slow doubling"


map = {"count": 0}


@retry(times=3)
def func():
    map["count"] += 1

    if map["count"] < 2:
        raise ValueError("Should go into retry")
    return "ok"


assert func() == "ok"


@retry(times=2)
def func_fail():
    for _ in range(3):
        if _ < 2:
            raise ValueError("Something unexpected occured!!")
    return "ok"


try:
    func_fail()
    raise AssertionError("Should raise Exception")
except ValueError:
    pass


@retry(times=3)
def add(a, b=0):
    return a + b


assert add(2, 5) == 7


try:

    @retry(times=0)
    def fail_func():
        pass

except ValueError:
    pass
