# --- Stack class (from slides) ---
class Stack:
    def __init__(self):
        self._data = []
    def push(self, x):
        self._data.append(x)
    def pop(self):
        if not self._data:
            raise IndexError("pop from empty stack")
        return self._data.pop()
    def peek(self):
        if not self._data:
            raise IndexError("peek from empty stack")
        return self._data[-1]
    def is_empty(self):
        return not self._data

# --- Function that *uses* Stack ---
def valid_parentheses(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    st = Stack()
    for ch in s:
        if ch in '([{':
            st.push(ch)                     # push
            # break
        elif ch in ')]}':
            if st.is_empty() or st.peek() != pairs[ch]:
                return False
            st.pop()                        # pop
            # break
    return st.is_empty()

# --- Run it (trace these) ---
print(valid_parentheses("([]){}"))   # True
print(valid_parentheses("([)]"))     # False
