# ── STATIC ARRAY LIMITATION: Once front moves forward,
#    those empty slots at the front CANNOT be reused.
#    isFull() checks the rear index, not actual count.

class LinearQueue:
    def __init__(self, size):
        self.queue = [None] * size
        self.size = size
        self.front = -1
        self.rear = -1

    def isEmpty(self):
        return self.front == -1

    # Limitation: checks rear position, not actual free space
    def isFull(self):
        return self.rear == self.size - 1

    def enqueue(self, item):
        if self.isFull():
            print(f"Queue Full! Cannot add '{item}'")
            print("(Even if front slots are empty — this is the Linear Queue limitation!)")
        else:
            if self.front == -1:
                self.front = 0
            self.rear += 1
            self.queue[self.rear] = item
            print(f"Enqueued: {item}")

    def dequeue(self):
        if self.isEmpty():
            print("Queue Empty! Nothing to remove")
            return None
        item = self.queue[self.front]
        self.queue[self.front] = None   # Slot emptied but NEVER reused
        if self.front == self.rear:     # Last element removed
            self.front = self.rear = -1
        else:
            self.front += 1
        print(f"Dequeued: {item}")
        return item

    def display(self):
        print("Queue:", self.queue)


# ── Test ──
q = LinearQueue(5)
q.enqueue("A")
q.enqueue("B")
q.enqueue("C")
q.dequeue()         # A removed, slot 0 is wasted
q.dequeue()         # B removed, slot 1 is wasted
q.display()         # [None, None, C, None, None]
q.enqueue("D")
q.enqueue("E")
q.enqueue("F")      # Full — even though 2 slots at front are empty!
q.display()