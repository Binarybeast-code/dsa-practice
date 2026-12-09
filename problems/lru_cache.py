"""Apply hash table + linked list: LRU Cache.

get and put must both be O(1). When capacity is exceeded, evict the
least recently used key. A get or put counts as "using" a key.
Rules: no OrderedDict, no functools.lru_cache. Combine a dict with
your own doubly linked list (like your Deque).

Why it matters: caching is everywhere in real systems (web servers,
databases, model-serving / embedding caches in AI apps).
"""


class LRUCache:
    def __init__(self, capacity: int) -> None:
        raise NotImplementedError

    def get(self, key: int) -> int:
        """Return the value for key (marking it most recent), or -1."""
        raise NotImplementedError

    def put(self, key: int, value: int) -> None:
        """Insert or update key; evict the least recently used if over capacity."""
        raise NotImplementedError
