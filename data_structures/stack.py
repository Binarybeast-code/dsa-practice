"""Stack (LIFO) backed by a Python list.

Invariant: the top of the stack is always the last element of self._items.
"""


class Stack:
    def __init__(self) -> None:
        """Create an empty stack."""
        self._items: list[int] = []

    def push(self, value: int) -> None:
        """Add value to the top. O(1) amortised: list.append adds at the end
        without moving other elements (occasional resizing averages out)."""
        self._items.append(value)

    def pop(self) -> int:
        """Remove and return the top value. Raise IndexError if empty."""
        if self.is_empty():
            raise IndexError("pop from empty index")
        return self._items.pop()

    def peek(self) -> int:
        """Return the top value without removing it. Raise IndexError if empty."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def size(self) -> int:
        return len(self._items)
