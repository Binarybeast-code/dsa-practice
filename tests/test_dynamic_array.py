import pytest

from data_structures.dynamic_array import DynamicArray


def test_starts_empty():
    arr = DynamicArray(2)
    assert arr.get_size() == 0
    assert arr.get_capacity() == 2


def test_push_and_get():
    arr = DynamicArray(4)
    arr.push_back(1)
    arr.push_back(2)
    assert arr.get(0) == 1
    assert arr.get(1) == 2
    assert arr.get_size() == 2


def test_set_overwrites():
    arr = DynamicArray(2)
    arr.push_back(5)
    arr.set(0, 9)
    assert arr.get(0) == 9


def test_push_when_full_doubles_capacity():
    arr = DynamicArray(1)
    arr.push_back(1)
    assert arr.get_capacity() == 1
    arr.push_back(2)
    assert arr.get_capacity() == 2
    arr.push_back(3)
    assert arr.get_capacity() == 4
    assert [arr.get(i) for i in range(3)] == [1, 2, 3]


def test_resize_keeps_elements():
    arr = DynamicArray(2)
    arr.push_back(7)
    arr.push_back(8)
    arr.resize()
    assert arr.get_capacity() == 4
    assert arr.get_size() == 2
    assert arr.get(1) == 8


def test_pop_back():
    arr = DynamicArray(2)
    arr.push_back(1)
    arr.push_back(2)
    assert arr.pop_back() == 2
    assert arr.get_size() == 1
    assert arr.pop_back() == 1
    assert arr.get_size() == 0


def test_pop_empty_raises():
    with pytest.raises(IndexError):
        DynamicArray(1).pop_back()


@pytest.mark.parametrize("index", [-1, 1, 5])
def test_get_out_of_range_raises(index):
    arr = DynamicArray(4)
    arr.push_back(1)
    with pytest.raises(IndexError):
        arr.get(index)


def test_set_out_of_range_raises():
    arr = DynamicArray(4)  # capacity 4 but size 0 -> index 0 is not valid
    with pytest.raises(IndexError):
        arr.set(0, 1)


def test_many_pushes():
    arr = DynamicArray(1)
    for i in range(1000):
        arr.push_back(i)
    assert arr.get_size() == 1000
    assert arr.get_capacity() == 1024
    assert arr.get(999) == 999
