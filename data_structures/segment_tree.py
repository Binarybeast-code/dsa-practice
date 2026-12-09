"""Segment tree for range-sum queries with point updates.

Invariant: each node stores the sum of nums[left..right] for the range it
covers; a node's value equals the sum of its two children.
"""


class SegmentTree:
    def __init__(self, nums: list[int]) -> None:
        """Build the tree from nums in O(n). nums is non-empty."""
        raise NotImplementedError

    def update(self, index: int, val: int) -> None:
        """Set nums[index] = val in O(log n)."""
        raise NotImplementedError

    def query(self, left: int, right: int) -> int:
        """Return sum(nums[left..right]) inclusive, in O(log n)."""
        raise NotImplementedError
