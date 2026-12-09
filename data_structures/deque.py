"""Double-ended queue (build it with a doubly linked list, not collections.deque).

Invariant: for every node, node.next.prev is node and node.prev.next is node.
(Tip: sentinel head and tail nodes make every insert/remove the same code.)
"""


class Deque:
    def __init__(self) -> None:
        """Create an empty deque."""
        raise NotImplementedError

    def is_empty(self) -> bool:
        raise NotImplementedError

    def append(self, value: int) -> None:
        """Add value to the right end."""
        raise NotImplementedError

    def append_left(self, value: int) -> None:
        """Add value to the left end."""
        raise NotImplementedError

    def pop(self) -> int:
        """Remove and return the rightmost value, or -1 if empty."""
        raise NotImplementedError

    def pop_left(self) -> int:
        """Remove and return the leftmost value, or -1 if empty."""
        raise NotImplementedError
