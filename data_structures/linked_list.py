"""Singly linked list.

Invariant: following .next from the head visits every node exactly once
and ends at None. (Tip: a dummy head node removes most edge cases.)
"""


class ListNode:
    def __init__(self, val: int, next_node: "ListNode | None" = None) -> None:
        self.val = val
        self.next = next_node


class LinkedList:
    def __init__(self) -> None:
        """Create an empty list."""
        raise NotImplementedError

    def get(self, index: int) -> int:
        """Return the value at index (0-based), or -1 if index is invalid."""
        raise NotImplementedError

    def insert_head(self, val: int) -> None:
        """Insert val at the front."""
        raise NotImplementedError

    def insert_tail(self, val: int) -> None:
        """Insert val at the end."""
        raise NotImplementedError

    def remove(self, index: int) -> bool:
        """Remove the node at index. Return True if removed, False if invalid."""
        raise NotImplementedError

    def get_values(self) -> list[int]:
        """Return all values from head to tail."""
        raise NotImplementedError
