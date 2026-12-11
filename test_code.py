import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([3, 1, 4, 1, 5, 9, 2], [1, 1, 2, 3, 4, 5, 9]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([], []),
        ([42], [42]),
        ([0, -3, 2, -1], [-3, -1, 0, 2]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_mutates_and_returns_the_original_list():
    numbers = [3, 2, 1]

    result = bubble_sort(numbers)

    assert result is numbers
    assert numbers == [1, 2, 3]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([-2, -1, 0, 1, 2], 10),
        ([4], 16),
        ([], 0),
        ([1.5, 2.5], 8.5),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_an_iterable():
    assert sum_of_squares(n for n in range(5)) == 30
