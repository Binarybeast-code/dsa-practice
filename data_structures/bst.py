"""Binary search tree used as an ordered map (key -> value).

Invariant: for every node, all keys in its left subtree are smaller and
all keys in its right subtree are larger. Keys are unique.
"""


class TreeNode:
    def __init__(self, key: int, val: int) -> None:
        self.key = key
        self.val = val
        self.left: "TreeNode | None" = None
        self.right: "TreeNode | None" = None


class TreeMap:
    def __init__(self) -> None:
        """Create an empty map."""
        raise NotImplementedError

    def insert(self, key: int, val: int) -> None:
        """Insert key -> val. If key exists, update its value."""
        raise NotImplementedError

    def get(self, key: int) -> int:
        """Return the value for key, or -1 if not found."""
        raise NotImplementedError

    def get_min(self) -> int:
        """Return the value of the smallest key, or -1 if empty."""
        raise NotImplementedError

    def get_max(self) -> int:
        """Return the value of the largest key, or -1 if empty."""
        raise NotImplementedError

    def remove(self, key: int) -> None:
        """Remove key if present (handle 0, 1 and 2 children)."""
        raise NotImplementedError

    def get_inorder_keys(self) -> list[int]:
        """Return all keys in ascending order."""
        raise NotImplementedError
