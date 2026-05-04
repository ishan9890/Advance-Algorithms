stack = []
MAX_SIZE = 5

def push(item):
    if isFull():
        print("Stack is Full!")
    else:
        stack.append(item)
        print(f"Pushed: {item} | Stack: {stack}")

def pop():
    if isEmpty():
        print("Stack is Empty!")
    else:
        print(f"Popped: {stack.pop()} | Stack: {stack}")

def isEmpty():
    return len(stack) == 0

def isFull():
    return len(stack) == MAX_SIZE

def stackPop():
    if isEmpty():
        print("Stack is Empty!")
    else: 
        print(f"Top item: {stack[-1]}")

def top():
    if isEmpty():
        print("Stack is Empty!")
    else:
        print(f"Top: {stack[-1]} | Stack: {stack}")


push(10)
push(20)
push(30)
top()        
pop()
top()       