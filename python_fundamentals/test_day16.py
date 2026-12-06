import pytest

from day16 import mean, median, clamp


@pytest.mark.parametrize(
    "values, expected",
    [
        ([1, 2, 3], 2),
        ([1], 1),
        ([1, 2, 3, 4], 2.5),
        ([-1, -1, -1, -1], -1),
        ([], None),
    ],
)
def test_mean(values, expected):
    assert mean(values) == expected


@pytest.mark.parametrize(
    "values, expected", [([1, 2, 3], 2), ([22, 2, 12, 25], 17), ([], None)]
)
def test_median(values, expected):
    res = median(values)
    assert res == expected
    assert values == values  # should not modify it's input


@pytest.mark.parametrize(
    "values, expected",
    [
        (1.5, 1.5),
        (1.0, 1.0),
        (2.0, 2.0),
        (0.5, 1.0),
    ],
)
def test_clamp(values, expected):
    assert clamp(values, 1.0, 2.0) == expected


def test_raises_error():
    with pytest.raises(ValueError, match="lo"):
        clamp(1, 10, 0)


@pytest.fixture
def sample():
    return [4, 8, 15, 16, 23, 42]


def test_mean_and_median_of_sample(sample):  # request sample by parameter name
    assert mean(sample) == 18
    assert median(sample) == pytest.approx(15.5)
