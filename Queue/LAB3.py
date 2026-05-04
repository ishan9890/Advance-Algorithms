# ── Higher priority number = served first
#    Equal priority = FIFO (whoever came first)

class PriorityQueue:
    def __init__(self):
        self.queue = []   # Each item: (priority, order, data)
        self.order = 0    # Tracks insertion order for FIFO tie-breaking

    def enqueue(self, item, priority):
        self.queue.append((priority, self.order, item))
        self.order += 1
        print(f"Added: '{item}' | Priority: {priority}")

    def dequeue(self):
        if self.isEmpty():
            print("Queue Empty!")
            return None
        # Find index of highest priority (largest number), FIFO if tie
        best = 0
        for i in range(1, len(self.queue)):
            if self.queue[i][0] > self.queue[best][0]:
                best = i
            elif self.queue[i][0] == self.queue[best][0]:
                if self.queue[i][1] < self.queue[best][1]:  # Earlier order wins
                    best = i
        priority, _, item = self.queue.pop(best)
        print(f"Serving: '{item}' | Priority: {priority}")
        return item

    def isEmpty(self):
        return len(self.queue) == 0


# ── Hospital ER Test ──
print("=== Hospital ER ===")
er = PriorityQueue()
er.enqueue("John  - Headache",    priority=1)
er.enqueue("Alice - Heart Attack",priority=3)
er.enqueue("Bob   - Broken Arm",  priority=2)
er.enqueue("Sara  - Chest Pain",  priority=3)  # Same as Alice → FIFO

print()
while not er.isEmpty():
    er.dequeue()