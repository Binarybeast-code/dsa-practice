from data_structures.deque import Deque


def test_empty():
    d = Deque()
    assert d.is_empty()
    assert d.pop() == -1
    assert d.pop_left() == -1


def test_append_and_pop_like_stack():
    d = Deque()
    d.append(1)
    d.append(2)
    assert d.pop() == 2
    assert d.pop() == 1
    assert d.is_empty()


def test_append_and_pop_left_like_queue():
    d = Deque()
    d.append(1)
    d.append(2)
    assert d.pop_left() == 1
    assert d.pop_left() == 2


def test_append_left():
    d = Deque()
    d.append_left(1)
    d.append_left(2)  # [2, 1]
    assert d.pop() == 1
    assert d.pop() == 2


def test_mixed_both_ends():
    d = Deque()
    d.append(2)
    d.append_left(1)
    d.append(3)  # [1, 2, 3]
    assert d.pop_left() == 1
    assert d.pop() == 3
    assert d.pop_left() == 2
    assert d.is_empty()


def test_reuse_after_empty():
    d = Deque()
    d.append(1)
    d.pop_left()
    d.append_left(7)
    assert not d.is_empty()
    assert d.pop() == 7
