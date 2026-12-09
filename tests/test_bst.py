from data_structures.bst import TreeMap


def build(keys):
    tm = TreeMap()
    for k in keys:
        tm.insert(k, k * 10)
    return tm


def test_empty():
    tm = TreeMap()
    assert tm.get(1) == -1
    assert tm.get_min() == -1
    assert tm.get_max() == -1
    assert tm.get_inorder_keys() == []


def test_insert_and_get():
    tm = build([5, 3, 8])
    assert tm.get(3) == 30
    assert tm.get(8) == 80
    assert tm.get(4) == -1


def test_insert_existing_key_updates_value():
    tm = TreeMap()
    tm.insert(1, 100)
    tm.insert(1, 200)
    assert tm.get(1) == 200
    assert tm.get_inorder_keys() == [1]


def test_min_max():
    tm = build([5, 3, 8, 1, 9])
    assert tm.get_min() == 10
    assert tm.get_max() == 90


def test_inorder_is_sorted():
    tm = build([5, 3, 8, 1, 4, 7, 9])
    assert tm.get_inorder_keys() == [1, 3, 4, 5, 7, 8, 9]


def test_remove_leaf():
    tm = build([5, 3, 8])
    tm.remove(3)
    assert tm.get_inorder_keys() == [5, 8]


def test_remove_node_with_one_child():
    tm = build([5, 3, 1])
    tm.remove(3)
    assert tm.get_inorder_keys() == [1, 5]
    assert tm.get(1) == 10


def test_remove_node_with_two_children():
    tm = build([5, 3, 8, 7, 9])
    tm.remove(8)
    assert tm.get_inorder_keys() == [3, 5, 7, 9]
    assert tm.get(9) == 90


def test_remove_root_with_two_children():
    tm = build([5, 3, 8, 1, 4, 7, 9])
    tm.remove(5)
    assert tm.get_inorder_keys() == [1, 3, 4, 7, 8, 9]
    assert tm.get(5) == -1


def test_remove_missing_key_is_noop():
    tm = build([2, 1, 3])
    tm.remove(42)
    assert tm.get_inorder_keys() == [1, 2, 3]


def test_remove_everything():
    keys = [5, 3, 8, 1, 4, 7, 9]
    tm = build(keys)
    for k in keys:
        tm.remove(k)
    assert tm.get_inorder_keys() == []
    assert tm.get_min() == -1
