from data_structures.linked_list import LinkedList


def test_empty():
    ll = LinkedList()
    assert ll.get_values() == []
    assert ll.get(0) == -1


def test_insert_head():
    ll = LinkedList()
    ll.insert_head(1)
    ll.insert_head(2)
    assert ll.get_values() == [2, 1]


def test_insert_tail():
    ll = LinkedList()
    ll.insert_tail(1)
    ll.insert_tail(2)
    assert ll.get_values() == [1, 2]


def test_mixed_inserts_and_get():
    ll = LinkedList()
    ll.insert_tail(2)
    ll.insert_head(1)
    ll.insert_tail(3)
    assert ll.get(0) == 1
    assert ll.get(2) == 3
    assert ll.get(3) == -1
    assert ll.get(-1) == -1


def test_remove_head_middle_tail():
    ll = LinkedList()
    for v in [1, 2, 3, 4]:
        ll.insert_tail(v)
    assert ll.remove(0) is True  # head
    assert ll.get_values() == [2, 3, 4]
    assert ll.remove(1) is True  # middle
    assert ll.get_values() == [2, 4]
    assert ll.remove(1) is True  # tail
    assert ll.get_values() == [2]


def test_insert_tail_after_removing_tail():
    # Classic bug: a stale tail pointer after removing the last node.
    ll = LinkedList()
    ll.insert_tail(1)
    ll.insert_tail(2)
    ll.remove(1)
    ll.insert_tail(3)
    assert ll.get_values() == [1, 3]


def test_remove_only_element_then_reuse():
    ll = LinkedList()
    ll.insert_tail(1)
    assert ll.remove(0) is True
    assert ll.get_values() == []
    ll.insert_tail(5)
    ll.insert_head(4)
    assert ll.get_values() == [4, 5]


def test_remove_invalid():
    ll = LinkedList()
    assert ll.remove(0) is False
    ll.insert_tail(1)
    assert ll.remove(1) is False
    assert ll.remove(-1) is False
    assert ll.get_values() == [1]
