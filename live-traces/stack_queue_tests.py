# --- Reuse the Stack and Queue from above or re-define quickly here ---
from collections import deque

class Stack:
    def __init__(self): self._data = []
    def push(self, x): self._data.append(x)
    def pop(self):
        if not self._data: raise IndexError("pop from empty stack")
        return self._data.pop()
    def peek(self):
        if not self._data: raise IndexError("peek from empty stack")
        return self._data[-1]
    def is_empty(self): return not self._data

class Queue:
    def __init__(self): self._data = deque()
    def enqueue(self, x): self._data.append(x)
    def dequeue(self):
        if not self._data: raise IndexError("dequeue from empty queue")
        return self._data.popleft()
    def peek(self):
        if not self._data: raise IndexError("peek from empty queue")
        return self._data[0]
    def is_empty(self): return not self._data

# --- Tiny "tests" to trace ---
# Passing: Stack LIFO
s = Stack()
s.push(1); s.push(2)
assert s.peek() == 2
assert s.pop() == 2
assert s.pop() == 1

# Intentional failing test (observe AssertionError, then fix)
q = Queue()
q.enqueue("A"); q.enqueue("B")
assert q.dequeue() == "B"   # <-- will FAIL (FIFO returns "A"); change to "A" after reading the failure
# break

# After fixing the line above to "A", add one more check:
# assert q.peek() == "B"
