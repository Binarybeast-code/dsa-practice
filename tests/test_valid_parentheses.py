import pytest

from problems.valid_parentheses import is_valid_parentheses


@pytest.mark.parametrize("s", ["", "()", "()[]{}", "{[()]}", "([]{})"])
def test_valid(s):
    assert is_valid_parentheses(s) is True


@pytest.mark.parametrize("s", ["(", ")", "(]", "([)]", "((", "())", "]["])
def test_invalid(s):
    assert is_valid_parentheses(s) is False
