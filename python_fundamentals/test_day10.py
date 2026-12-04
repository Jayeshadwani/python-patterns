from day10 import safe_divide, ValidationError, validate_age, call_with_retry

assert safe_divide(10, 2) == 5
assert safe_divide(1, 0) == None

try:
    safe_divide("a", 2)
    raise AssertionError("expection TypeError")
except TypeError:
    pass


assert validate_age("42") == 42
assert validate_age(0) == 0 and validate_age(150) == 150

for bad in ("abc", None, -1, 151, "3.5"):
    try:
        validate_age(bad)
        raise AssertionError(f"expected ValidationError for {bad}")
    except ValidationError as e:
        assert e.field == "age"
        assert str(e).startswith("age: ")


calls = {"n": 0}


def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ValueError("down")
    return "ok"


assert call_with_retry(flaky, attempts=3) == "ok"
assert calls["n"] == 3

calls["n"] = 0


def always_fails():
    calls["n"] += 1
    raise ConnectionError(f"still down {calls["n"]}")


try:
    call_with_retry(always_fails, attempts=2)
    raise AssertionError("expected ConnectionError")
except ConnectionError as e:
    assert str(e) == "still down 2"

assert calls["n"] == 2

try:
    call_with_retry(flaky, attempts=0)
    raise AssertionError("expected ValueError")
except ValueError:
    pass


print("All tests passed")
