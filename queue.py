
from collections import deque

class Queue:
    
    # A simple FIFO queue backed by collections.deque.

    # Public API:
    #   - enqueue(x): add x to the back (returns None)
    #   - dequeue(): remove and return the front; raises IndexError if empty
    #   - peek(): return the front without removing; raises IndexError if empty
    #   - is_empty(): return True if no items, else False

    # Complexity targets:
    #   - enqueue/dequeue/peek/is_empty: O(1) time; space proportional to size
    

    def __init__(self):
        # """Initialize an empty queue."""
        self._data = deque()

    def enqueue(self, x):
        # """
        # Add value x to the back of the queue.
        # Returns: None
        # Complexity: O(1)
        # """
        # # TODO: append x to the right end
        raise NotImplementedError

    def dequeue(self):
        # """
        # Remove and return the value at the front of the queue.
        # Raises: IndexError if the queue is empty.
        # Complexity: O(1)
        # """
        # # TODO: guard empty, then popleft and return it
        raise NotImplementedError

    def peek(self):
        # """
        # Return the current front value without removing it.
        # Raises: IndexError if the queue is empty.
        # Complexity: O(1)
        # """
        # # TODO: guard empty, then return the leftmost element without removing it
        raise NotImplementedError

    def is_empty(self):
        # """
        # Return True if the queue has no items, else False.
        # Complexity: O(1)
        # """
        # # TODO: return a boolean indicating emptiness
        raise NotImplementedError


# Suggested edge cases for students (keep in README/tests):
# - dequeue/peek on empty -> IndexError
# - single enqueue then dequeue -> returns same value
# - multiple enqueues/dequeues preserve FIFO order
# - mixed types are allowed
