import os, tempfile, time
import types

from day09 import read_lines, save_json, load_json, Timer

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "a.txt")

    with open(p, "w", encoding="utf-8") as f:
        f.write("one\n\n two \nthree")
    assert read_lines(p) == ["one", "two", "three"]

    j = os.path.join(d, "x.json")
    abc_json = os.path.join(os.path.dirname(__file__), "abc.json")
    assert load_json(abc_json) == {"a": 1, "b": 2}
    assert save_json(j, {"x": 1}) is None
    assert load_json(j, default="hello") == {"x": 1}


# TODO: elapsed is about 0.02 after a sleep(0.02)

with Timer() as t:
    time.sleep(0.02)
assert 0.015 < t.elapsed < 1.0

# TODO: Timer sets elapsed even if the body raises, and deos not swallow it.

try:
    with Timer() as t2:
        raise ValueError("boom")
except ValueError:
    pass
else:
    raise AssertionError("should have raised")
finally:
    assert isinstance(t2.elapsed, float)


print("All tests passed.")
