import pytest

from problems.two_sum import two_sum


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),  # same value twice
        ([-1, -2, -3, -4], -7, [2, 3]),  # negatives
        ([0, 4, 3, 0], 0, [0, 3]),  # zeros
    ],
)
def test_two_sum(nums, target, expected):
    assert two_sum(nums, target) == expected


def test_large_input_is_fast():
    nums = list(range(200_000))
    assert two_sum(nums, 399_997) == [199_998, 199_999]
