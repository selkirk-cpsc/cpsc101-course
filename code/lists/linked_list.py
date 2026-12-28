class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None
        self._size = 0


    def _traverse(self, index):
        """
        Return the node at position index.
        """
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")

        current = self.head

        for _ in range(index):
            current = current.next

        return current


    def size(self):
        return self._size


    def is_empty(self):
        return self._size == 0


    def add(self, value):
        """
        Add a new node to the front (head) of the list.
        """
        new_node = Node(value)

        new_node.next = self.head
        self.head = new_node

        self._size += 1


    def append(self, value):
        """
        Add a new node to the end of the list.
        """
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
        else:
            last = self._traverse(self._size - 1)
            last.next = new_node

        self._size += 1


    def insert(self, index, value):
        if index < 0 or index > self._size:
            raise IndexError("Index out of range")

        if index == 0:
            self.add(value)
            return

        new_node = Node(value)

        prev = self._traverse(index - 1)

        new_node.next = prev.next
        prev.next = new_node

        self._size += 1


    def remove(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")

        if index == 0:
            removed = self.head.data
            self.head = self.head.next
        else:
            prev = self._traverse(index - 1)

            removed = prev.next.data
            prev.next = prev.next.next

        self._size -= 1
        return removed


    def get(self, index):
        return self._traverse(index).data


    def set(self, index, value):
        self._traverse(index).data = value

    
    def __str__(self):
        elements = []
        current = self.head

        while current is not None:
            elements.append(str(current.data))
            current = current.next

        return "[" + ", ".join(elements) + "]"


    def __repr__(self):
        values = []
        current = self.head

        while current is not None:
            values.append(repr(current.data))
            current = current.next

        return "[" + " -> ".join(values) + " -> None]"
