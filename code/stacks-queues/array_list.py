class ArrayList:

    def __init__(self, capacity=4):
        self._capacity = capacity
        self._size = 0
        self._data = [None] * capacity

    def _resize(self):
        new_capacity = self._capacity * 2
        new_data = [None] * new_capacity

        for i in range(self._size):
            new_data[i] = self._data[i]

        self._data = new_data
        self._capacity = new_capacity

    def append(self, value):
        if self._size == self._capacity:
            self._resize()

        self._data[self._size] = value
        self._size += 1

    def add(self, value):
        if self._size == self._capacity:
            self._resize()

        # shift elements to the right
        for i in range(self._size, 0, -1):
            self._data[i] = self._data[i-1]

        self._data[0] = value
        self._size += 1
        

    def insert(self, index, value):
        if index < 0 or index > self._size:
            raise IndexError("Index out of range")

        if self._size == self._capacity:
            self._resize()

        if index == 0:
            self.add(value)
        else:
            # shift elements to the right
            for i in range(self._size, index, -1):
                self._data[i] = self._data[i-1]

            self._data[index] = value

        self._size += 1

    def remove(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")

        removed = self._data[index]
        # shift elements to the left
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i+1]

        self._data[self._size-1] = None    # optional: help garbage collector
        self._size -= 1
        return removed

    def get(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")
        return self._data[index]

    def set(self, index, value):
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")
        self._data[index] = value

    def size(self):
        return self._size

    def is_empty(self):
        if self._size == 0:
            return True
        else:
            return False

    def __str__(self):
        elements = []
        for i in range(self._size):
            elements.append(str(self._data[i]))
        return "[" + ", ".join(elements) + "]"

    def __repr__(self):
        return f"ArrayList(size={self._size}, capacity={self._capacity}, data={self._data})"