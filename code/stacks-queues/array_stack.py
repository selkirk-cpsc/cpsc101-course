from stack_adt import StackADT
from array_list import ArrayList

class ArrayStack(StackADT):

    def __init__(self):
        self._data = ArrayList()

    def size(self):
        return self._data.size()

    def is_empty(self):
        return self._data.is_empty()

    def push(self, x):
        self._data.append(x)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.remove(self.size() - 1)

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data.get(self.size() - 1)

    def __str__(self):
        if self.is_empty():
            return "[]"
        return f"{str(self._data)} (top={self.peek()})"

    def __repr__(self):
        if self.is_empty():
            return f"ArrayStack(_data=[])"
        else:
            return f"ArrayStack(_data={self._data}, top={self.peek()!r})"