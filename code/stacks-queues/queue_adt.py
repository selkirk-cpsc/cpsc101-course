class QueueADT:
    def size(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def enqueue(self, x):
        raise NotImplementedError

    def dequeue(self):
        raise NotImplementedError

    def front(self):
        raise NotImplementedError