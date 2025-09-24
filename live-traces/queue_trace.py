# --- Queue class (from slides) ---
from collections import deque

class Queue:
    def __init__(self):
        self._data = deque()
    def enqueue(self, x):
        self._data.append(x)               # right end
    def dequeue(self):
        if not self._data:
            raise IndexError("dequeue from empty queue")
        return self._data.popleft()        # left end
    def peek(self):
        if not self._data:
            raise IndexError("peek from empty queue")
        return self._data[0]
    def is_empty(self):
        return not self._data

# --- Demo using the class ---
def demo_queue():
    q = Queue()
    q.enqueue("A")     # enqueue
    q.enqueue("B")
    q.enqueue("C")
    first = q.dequeue()         # should be "A"
    # break
    q.enqueue("D")
    front = q.peek()            # should be "B"
    return first, list(q._data), front

print(demo_queue())   # ('A', ['B', 'C', 'D'], 'B')
