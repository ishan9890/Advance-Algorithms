# ── Circular Queue: uses modulo (%) to wrap rear pointer
#    back to start — reusing the empty slots at the front!

class CircularQueue:
    def __init__(self, size):
        self.queue = [None] * size
        self.size = size
        self.front = -1
        self.rear = -1

    def isEmpty(self):
        return self.front == -1

    def isFull(self):
        # Wraps around using modulo
        return (self.rear + 1) % self.size == self.front

    def enqueue(self, item):
        if self.isFull():
            print(f"Queue Full! Cannot add '{item}'")
        else:
            if self.front == -1:
                self.front = 0
            self.rear = (self.rear + 1) % self.size   # Wrap around!
            self.queue[self.rear] = item
            print(f"Enqueued: {item}")

    def dequeue(self):
        if self.isEmpty():
            print("Queue Empty!")
            return None
        item = self.queue[self.front]
        self.queue[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size  # Wrap around!
        print(f"Dequeued: {item}")
        return item

    def display(self):
        print("Queue:", self.queue)


# ── Test ──
cq = CircularQueue(5)
cq.enqueue("A")
cq.enqueue("B")
cq.enqueue("C")
cq.dequeue()        # A removed — slot 0 freed
cq.dequeue()        # B removed — slot 1 freed
cq.display()
cq.enqueue("D")
cq.enqueue("E")
cq.enqueue("F")     # Wraps around and fills slot 0 and 1 — No waste!
cq.display()