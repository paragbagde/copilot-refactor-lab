import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([1, 2, 3], [1, 2, 3]),
        ([2, 1, 2, 1], [1, 1, 2, 2]),
        ([-3, 0, -1, 2], [-3, -1, 0, 2]),
        ([], []),
        ([42], [42]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_sorts_list_in_place():
    values = [3, 1, 2]

    result = bubble_sort(values)

    assert result is values
    assert values == [1, 2, 3]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-2, -3, 4], 29),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_iterables():
    numbers = (number for number in range(4))

    assert sum_of_squares(numbers) == 14
