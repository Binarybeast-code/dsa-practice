"""Directed graph using an adjacency list (dict[int, set[int]]).

Invariant: dst is in adj[src] exactly when the edge src -> dst exists.
"""


class Graph:
    def __init__(self) -> None:
        """Create an empty graph."""
        raise NotImplementedError

    def add_edge(self, src: int, dst: int) -> None:
        """Add a directed edge src -> dst (create vertices if needed)."""
        raise NotImplementedError

    def remove_edge(self, src: int, dst: int) -> bool:
        """Remove edge src -> dst. Return True if it existed."""
        raise NotImplementedError

    def has_path(self, src: int, dst: int) -> bool:
        """Return True if dst is reachable from src (BFS or DFS).
        A vertex always has a path to itself if it exists in the graph."""
        raise NotImplementedError
