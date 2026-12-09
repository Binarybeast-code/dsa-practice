from data_structures.hash_table import HashTable


def test_empty():
    ht = HashTable(4)
    assert ht.get_size() == 0
    assert ht.get_capacity() == 4
    assert ht.get(1) == -1


def test_insert_and_get():
    ht = HashTable(8)
    ht.insert(1, 10)
    ht.insert(2, 20)
    assert ht.get(1) == 10
    assert ht.get(2) == 20
    assert ht.get_size() == 2


def test_insert_existing_updates_without_growing_size():
    ht = HashTable(8)
    ht.insert(1, 10)
    ht.insert(1, 99)
    assert ht.get(1) == 99
    assert ht.get_size() == 1


def test_collisions():
    ht = HashTable(100)
    # With capacity 100, keys 1 and 101 collide under key % capacity.
    ht.insert(1, 1)
    ht.insert(101, 2)
    assert ht.get(1) == 1
    assert ht.get(101) == 2


def test_remove():
    ht = HashTable(8)
    ht.insert(1, 10)
    assert ht.remove(1) is True
    assert ht.get(1) == -1
    assert ht.get_size() == 0
    assert ht.remove(1) is False


def test_auto_resize_at_half_load():
    ht = HashTable(4)
    ht.insert(1, 1)
    assert ht.get_capacity() == 4
    ht.insert(2, 2)  # size 2 / capacity 4 = 0.5 -> resize
    assert ht.get_capacity() == 8
    assert ht.get(1) == 1
    assert ht.get(2) == 2


def test_manual_resize_rehashes():
    ht = HashTable(10)
    ht.insert(3, 30)
    ht.insert(13, 130)
    ht.resize()
    assert ht.get_capacity() == 20
    assert ht.get(3) == 30
    assert ht.get(13) == 130
    assert ht.get_size() == 2


def test_many_inserts_and_removes():
    ht = HashTable(2)
    for k in range(500):
        ht.insert(k, k * 2)
    for k in range(0, 500, 2):
        assert ht.remove(k) is True
    assert ht.get_size() == 250
    for k in range(500):
        assert ht.get(k) == (-1 if k % 2 == 0 else k * 2)
