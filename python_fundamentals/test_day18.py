from day18 import shallow, deep, equal_but_distinct, is_hashable, count_unique_objects
import pytest

orig = [[1, 2], [3]]

deep_copy = deep(orig)
deep_copy[0].append(99)

assert orig[0] == [1, 2] and deep_copy == [[1, 2, 99], [3]]

s = shallow(orig)
assert s == orig and s is not orig

s[0].append(99)
assert orig[0] == [1, 2, 99]


a, b = equal_but_distinct()
assert a == b and a is not b


@pytest.mark.parametrize(
    "value, expected",
    [
        ("a", True),
        ((1, 2), True),
        (None, True),
        ([], False),
        ({}, False),
        ((1, [2]), False),
    ],
)
def test_is_hashable(value, expected):
    assert is_hashable(value) == expected


x = [1]
assert count_unique_objects([x, x, [1]]) == 2
assert count_unique_objects([]) == 0

print("All tests passed")
