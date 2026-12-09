"""Disjoint set union (union-find) over vertices 0 .. n-1.

Invariant: following parent pointers from any vertex ends at its root, and
two vertices are in the same component exactly when they share a root.
Use path compression + union by rank/size for near-O(1) operations.
"""


class UnionFind:
    def __init__(self, n: int) -> None:
        """Create n singleton components: {0}, {1}, ..., {n-1}."""
        raise NotImplementedError

    def find(self, x: int) -> int:
        """Return the root of x's component."""
        raise NotImplementedError

    def is_same_component(self, x: int, y: int) -> bool:
        raise NotImplementedError

    def union(self, x: int, y: int) -> bool:
        """Merge the components of x and y.
        Return False if they were already in the same component."""
        raise NotImplementedError

    def get_num_components(self) -> int:
        raise NotImplementedError
