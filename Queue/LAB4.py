# ── Deque: insert and delete from BOTH ends

class Deque:
    def __init__(self, size):
        self.deque = [None] * size
        self.size = size
        self.front = -1
        self.rear = -1

    def isEmpty(self):
        return self.front == -1

    def isFull(self):
        return (self.rear + 1) % self.size == self.front

    def insertFront(self, item):
        if self.isFull():
            print("Deque Full!")
            return
        if self.isEmpty():
            self.front = self.rear = 0
        else:
            self.front = (self.front - 1) % self.size
        self.deque[self.front] = item
        print(f"Inserted at Front: {item}")

    def insertRear(self, item):
        if self.isFull():
            print("Deque Full!")
            return
        if self.isEmpty():
            self.front = self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.size
        self.deque[self.rear] = item
        print(f"Inserted at Rear: {item}")

    def deleteFront(self):
        if self.isEmpty():
            print("Deque Empty!")
            return None
        item = self.deque[self.front]
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        print(f"Deleted from Front: {item}")
        return item

    def deleteRear(self):
        if self.isEmpty():
            print("Deque Empty!")
            return None
        item = self.deque[self.rear]
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.rear = (self.rear - 1) % self.size
        print(f"Deleted from Rear: {item}")
        return item

    def display(self):
        if self.isEmpty():
            print("Deque: []")
            return
        result = []
        i = self.front
        while True:
            result.append(self.deque[i])
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print("Deque:", result)


# ── Test ──
d = Deque(6)
d.insertRear("B")
d.insertRear("C")
d.insertFront("A")   # Acts like a Stack push to front
d.display()          # [A, B, C]
d.deleteFront()      # Acts like Queue dequeue
d.deleteRear()       # Acts like Stack pop
d.display()          # [B]