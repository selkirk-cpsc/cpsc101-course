from queue_adt import QueueADT
from linked_list import LinkedList

class LinkedQueue(QueueADT):

    def __init__(self):
        self._data = LinkedList()

    def size(self):
        return self._data.size()

    def is_empty(self):
        return self._data.is_empty()

    def enqueue(self, x):
        self._data.append(x)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._data.remove(0)

    def front(self):
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self._data.get(0)

    def __str__(self):
        if self.is_empty():
            return "[]"
        return f"{self._data} (front={self.front()})"

    def __repr__(self):
        return f"LinkedQueue(data={self._data!r})"