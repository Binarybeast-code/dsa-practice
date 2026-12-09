"""Min-heap stored in a Python list (do not use heapq).

Invariant: for every index i, heap[i] <= heap[2i+1] and heap[i] <= heap[2i+2]
(0-indexed). Parent of i is (i - 1) // 2.
"""


class MinHeap:
    def __init__(self) -> None:
        """Create an empty heap."""
        raise NotImplementedError

    def push(self, val: int) -> None:
        """Add val (append, then sift up)."""
        raise NotImplementedError

    def pop(self) -> int:
        """Remove and return the smallest value, or -1 if empty."""
        raise NotImplementedError

    def top(self) -> int:
        """Return the smallest value without removing it, or -1 if empty."""
        raise NotImplementedError

    def heapify(self, nums: list[int]) -> None:
        """Replace the heap's contents with nums in O(n) (sift down from the
        last parent to the root)."""
        raise NotImplementedError
