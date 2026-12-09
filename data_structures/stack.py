"""Stack (LIFO) backed by a Python list.

Invariant: the top of the stack is always the last element of self._items.
"""


class Stack:
    def __init__(self) -> None:
        """Create an empty stack."""
        raise NotImplementedError

    def push(self, value: int) -> None:
        raise NotImplementedError

    def pop(self) -> int:
        """Remove and return the top value. Raise IndexError if empty."""
        raise NotImplementedError

    def peek(self) -> int:
        """Return the top value without removing it. Raise IndexError if empty."""
        raise NotImplementedError

    def is_empty(self) -> bool:
        raise NotImplementedError

    def size(self) -> int:
        raise NotImplementedError
