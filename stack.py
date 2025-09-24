# /src/stack.py
class Stack:
    """
    A simple LIFO stack backed by a Python list.

    Public API:
      - push(x): place x on top (returns None)
      - pop(): remove and return top item; raises IndexError if empty
      - peek(): return top item without removing; raises IndexError if empty
      - is_empty(): return True if no items, else False

    Complexity targets:
      - push/pop/peek/is_empty: O(1) time; space proportional to size
    """

    def __init__(self):
        """Initialize an empty stack."""
        self._data = []

    def push(self, x):
        """
        Put value x on top of the stack.
        Returns: None
        Complexity: amortized O(1)
        """
        # TODO: append x to internal storage
        raise NotImplementedError

    def pop(self):
        """
        Remove and return the top value.
        Raises: IndexError if the stack is empty.
        Complexity: O(1)
        """
        # TODO: guard empty, then remove from the end and return it
        raise NotImplementedError

    def peek(self):
        """
        Return the current top value without removing it.
        Raises: IndexError if the stack is empty.
        Complexity: O(1)
        """
        # TODO: guard empty, then return the last element
        raise NotImplementedError

    def is_empty(self):
        """
        Return True if the stack has no items, else False.
        Complexity: O(1)
        """
        # TODO: return a boolean indicating emptiness
        raise NotImplementedError


# Suggested edge cases for students (keep in README/tests):
# - pop/peek on empty -> IndexError
# - single push then pop -> returns same value
# - multiple pushes/pops preserve LIFO order
# - mixed types are allowed
