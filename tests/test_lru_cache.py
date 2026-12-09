from problems.lru_cache import LRUCache


def test_basic_get_put():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    assert c.get(3) == -1


def test_evicts_least_recently_used():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    c.get(1)  # 1 is now most recent -> 2 is LRU
    c.put(3, 3)  # evicts 2
    assert c.get(2) == -1
    assert c.get(1) == 1
    assert c.get(3) == 3


def test_put_existing_updates_and_refreshes():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    c.put(1, 10)  # update -> 1 most recent, 2 is LRU
    c.put(3, 3)  # evicts 2
    assert c.get(1) == 10
    assert c.get(2) == -1


def test_capacity_one():
    c = LRUCache(1)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == -1
    assert c.get(2) == 2


def test_many_operations():
    c = LRUCache(100)
    for i in range(1000):
        c.put(i, i)
    for i in range(900):
        assert c.get(i) == -1
    for i in range(900, 1000):
        assert c.get(i) == i
