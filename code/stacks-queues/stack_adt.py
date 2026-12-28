class StackADT:
    def size(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def push(self, x):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def peek(self):
        raise NotImplementedError