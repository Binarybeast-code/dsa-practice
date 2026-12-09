import pytest

from data_structures.stack import Stack


def test_empty():
    s = Stack()
    assert s.is_empty()
    assert s.size() == 0


def test_push_pop_is_lifo():
    s = Stack()
    for v in [1, 2, 3]:
        s.push(v)
    assert [s.pop(), s.pop(), s.pop()] == [3, 2, 1]
    assert s.is_empty()


def test_peek_does_not_remove():
    s = Stack()
    s.push(7)
    assert s.peek() == 7
    assert s.size() == 1


def test_pop_empty_raises():
    with pytest.raises(IndexError):
        Stack().pop()


def test_peek_empty_raises():
    with pytest.raises(IndexError):
        Stack().peek()
