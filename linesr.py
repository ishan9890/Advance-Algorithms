class LinearQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)
        print(f"Added: {item}")

    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue is Empty")
        else:
            item = self.queue.pop(0)
            print(f"Removed: {item}")

    def peek(self):
        if len(self.queue) == 0:
            print("Queue is Empty")
        else:
            print(f"Front: {self.queue[0]}")

    def display(self):
        if len(self.queue) == 0:
            print("Queue is Empty")
        else:
            print(f"Queue : {self.queue}")
            print(f"Size  : {len(self.queue)}")


q = LinearQueue()

while True:
    print("\n===== STUDENT MARKS QUEUE =====")
    print("1. Add Student Mark")
    print("2. Remove Student Mark")
    print("3. View Front Mark")
    print("4. Display All Marks")
    print("5. Exit")

    choice = input("Enter choice (1-5): ")

    if choice == "1":
        name  = input("Enter student name : ")
        marks = input("Enter marks        : ")
        item  = f"{name} ({marks})"
        q.enqueue(item)

    elif choice == "2":
        q.dequeue()

    elif choice == "3":
        q.peek()

    elif choice == "4":
        q.display()

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice! Enter 1 to 5.")