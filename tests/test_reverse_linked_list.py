import pytest

from data_structures.linked_list import ListNode
from problems.reverse_linked_list import reverse_linked_list


def from_list(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


@pytest.mark.parametrize(
    "values", [[], [1], [1, 2], [1, 2, 3, 4, 5]]
)
def test_reverse(values):
    assert to_list(reverse_linked_list(from_list(values))) == values[::-1]


def test_long_list():
    values = list(range(10_000))
    assert to_list(reverse_linked_list(from_list(values))) == values[::-1]
