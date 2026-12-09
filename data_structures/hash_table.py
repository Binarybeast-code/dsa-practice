"""Hash table (separate chaining OR open addressing - your choice).

Invariant: every key lives in the bucket/slot its hash points to, and
size / capacity < 0.5 after every insert (resize by doubling when the load
factor reaches 0.5).
"""


class HashTable:
    def __init__(self, capacity: int) -> None:
        """Create an empty table with the given number of buckets."""
        raise NotImplementedError

    def insert(self, key: int, value: int) -> None:
        """Insert or update key -> value. Double capacity when size/capacity >= 0.5."""
        raise NotImplementedError

    def get(self, key: int) -> int:
        """Return the value for key, or -1 if not found."""
        raise NotImplementedError

    def remove(self, key: int) -> bool:
        """Remove key. Return True if it existed."""
        raise NotImplementedError

    def get_size(self) -> int:
        """Number of key/value pairs stored."""
        raise NotImplementedError

    def get_capacity(self) -> int:
        """Number of buckets."""
        raise NotImplementedError

    def resize(self) -> None:
        """Double the capacity and rehash every key."""
        raise NotImplementedError
