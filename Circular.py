size = int(input("Enter queue size: "))
queue = [None] * size
front = -1
rear = -1

def is_full():
    return (rear + 1) % size == front

def is_empty():
    return front == -1

def enqueue():
    global front, rear
    if is_full():
        print("Queue is FULL")
        return
    value = input("Enter value: ")
    if front == -1:
        front = 0
    rear = (rear + 1) % size
    queue[rear] = value
    print(f"Enqueued {value}")

def dequeue():
    global front, rear
    if is_empty():
        print("Queue is EMPTY")
        return
    value = queue[front]
    if front == rear:
        front = rear = -1
    else:
        front = (front + 1) % size
    print(f"Dequeued: {value}")

def display():
    if is_empty():
        print("Queue: [empty]")
        return
    result = []
    i = front
    while True:
        result.append(queue[i])
        if i == rear:
            break
        i = (i + 1) % size
    print(f"Queue: {result}  | front={front}, rear={rear}")

while True:
    print("\n--- Circular Queue ---")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        enqueue()
    elif choice == "2":
        dequeue()
    elif choice == "3":
        display()
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Invalid choice!")