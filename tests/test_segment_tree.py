import random

from data_structures.segment_tree import SegmentTree


def test_single_element():
    st = SegmentTree([5])
    assert st.query(0, 0) == 5
    st.update(0, 7)
    assert st.query(0, 0) == 7


def test_full_and_partial_ranges():
    st = SegmentTree([1, 2, 3, 4, 5])
    assert st.query(0, 4) == 15
    assert st.query(1, 3) == 9
    assert st.query(2, 2) == 3
    assert st.query(0, 0) == 1
    assert st.query(4, 4) == 5


def test_update_then_query():
    st = SegmentTree([1, 2, 3, 4, 5])
    st.update(2, 10)  # [1, 2, 10, 4, 5]
    assert st.query(0, 4) == 22
    assert st.query(2, 3) == 14
    assert st.query(0, 1) == 3


def test_negative_numbers():
    st = SegmentTree([-1, 3, -2, 4])
    assert st.query(0, 3) == 4
    assert st.query(0, 2) == 0


def test_non_power_of_two_length():
    nums = [3, 1, 4, 1, 5, 9, 2]
    st = SegmentTree(nums)
    for left in range(len(nums)):
        for right in range(left, len(nums)):
            assert st.query(left, right) == sum(nums[left : right + 1])


def test_random_against_brute_force():
    rng = random.Random(7)
    nums = [rng.randint(-50, 50) for _ in range(200)]
    st = SegmentTree(nums)
    for _ in range(1000):
        if rng.random() < 0.4:
            i = rng.randrange(len(nums))
            val = rng.randint(-50, 50)
            nums[i] = val
            st.update(i, val)
        else:
            left = rng.randrange(len(nums))
            right = rng.randrange(left, len(nums))
            assert st.query(left, right) == sum(nums[left : right + 1])
