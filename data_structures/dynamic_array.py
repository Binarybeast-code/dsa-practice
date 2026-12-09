"""Dynamic (resizable) array.

Invariant: elements live in self._data[0 : self._size], and
0 <= self._size <= self._capacity == len(self._data).
"""


class DynamicArray:
    def __init__(self, capacity: int) -> None:
        """Create an empty array with the given capacity (capacity > 0)."""
        raise NotImplementedError

    def get(self, i: int) -> int:
        """Return the element at index i. Raise IndexError if out of range."""
        raise NotImplementedError

    def set(self, i: int, n: int) -> None:
        """Overwrite the element at index i. Raise IndexError if out of range."""
        raise NotImplementedError

    def push_back(self, n: int) -> None:
        """Append n. If the array is full, resize (double) first."""
        raise NotImplementedError

    def pop_back(self) -> int:
        """Remove and return the last element. Raise IndexError if empty."""
        raise NotImplementedError

    def resize(self) -> None:
        """Double the capacity, keeping all existing elements."""
        raise NotImplementedError

    def get_size(self) -> int:
        """Number of elements stored."""
        raise NotImplementedError

    def get_capacity(self) -> int:
        """Number of slots allocated."""
        raise NotImplementedError
