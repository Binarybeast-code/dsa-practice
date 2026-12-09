from problems.top_k_frequent import top_k_frequent


def test_basic():
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]


def test_single():
    assert top_k_frequent([7], 1) == [7]


def test_k_equals_unique_count():
    assert sorted(top_k_frequent([4, 5, 6, 4], 3)) == [4, 5, 6]


def test_negatives():
    assert sorted(top_k_frequent([-1, -1, 2, 2, 2, 3], 2)) == [-1, 2]


def test_large_input():
    nums = [i % 1000 for i in range(100_000)] + [5] * 50 + [9] * 40
    assert sorted(top_k_frequent(nums, 2)) == [5, 9]
