import pytest

from problems.reverse_in_place import reverse_in_place


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], []),
        ([1], [1]),
        ([1, 2], [2, 1]),
        ([1, 2, 3], [3, 2, 1]),
        ([1, 2, 3, 4], [4, 3, 2, 1]),
    ],
)
def test_reverse(nums, expected):
    original = nums
    result = reverse_in_place(nums)
    assert result is None  # works in place, returns nothing
    assert nums is original  # same list object
    assert nums == expected
