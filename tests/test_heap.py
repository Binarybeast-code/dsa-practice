import random

from data_structures.heap import MinHeap


def test_empty():
    h = MinHeap()
    assert h.top() == -1
    assert h.pop() == -1


def test_push_keeps_min_on_top():
    h = MinHeap()
    for v in [5, 3, 8, 1]:
        h.push(v)
    assert h.top() == 1


def test_pop_returns_sorted_order():
    h = MinHeap()
    for v in [5, 3, 8, 1, 9, 2]:
        h.push(v)
    assert [h.pop() for _ in range(6)] == [1, 2, 3, 5, 8, 9]
    assert h.pop() == -1


def test_duplicates():
    h = MinHeap()
    for v in [2, 2, 1, 1]:
        h.push(v)
    assert [h.pop() for _ in range(4)] == [1, 1, 2, 2]


def test_heapify():
    h = MinHeap()
    h.heapify([9, 4, 7, 1, 8, 2])
    assert h.top() == 1
    assert [h.pop() for _ in range(6)] == [1, 2, 4, 7, 8, 9]


def test_heapify_replaces_contents_and_then_push():
    h = MinHeap()
    h.push(100)
    h.heapify([3, 2])
    h.push(1)
    assert [h.pop() for _ in range(3)] == [1, 2, 3]
    assert h.pop() == -1


def test_heapify_does_not_change_callers_list():
    nums = [3, 1, 2]
    h = MinHeap()
    h.heapify(nums)
    h.pop()
    assert nums == [3, 1, 2]


def test_random_against_sorted():
    rng = random.Random(42)
    values = [rng.randint(-1000, 1000) for _ in range(500)]
    h = MinHeap()
    for v in values:
        h.push(v)
    assert [h.pop() for _ in range(len(values))] == sorted(values)
