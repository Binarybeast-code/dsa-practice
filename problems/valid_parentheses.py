"""Apply the stack: Valid Parentheses.

s contains only '()[]{}'. Return True if every bracket is closed by the
same type, in the correct order. Use your own Stack class.
"""

from data_structures.stack import Stack  # noqa: F401


def is_valid_parentheses(s: str) -> bool:

    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()

    for char in s:
        if char in pairs:
            if stack.is_empty():
                return False
            top = stack.pop()

            if top != pairs[char]:
                return False

        else:
            stack.push(char)

    return stack.is_empty()
