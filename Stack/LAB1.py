class Stack:
    def __init__(self, size):
        self.stack = []
        self.size = size

    def Push(self, item):
        if self.IsFull():
            print(f"Stack Full! Cannot push '{item}'")
        else:
            self.stack.append(item)
            print(f"Pushed: {item}")

    def Pop(self):
        if self.IsEmpty():
            print("Stack Empty! Nothing to pop")
            return None
        item = self.stack.pop()
        print(f"Popped: {item}")
        return item

    def IsFull(self):
        return len(self.stack) == self.size

    def IsEmpty(self):
        return len(self.stack) == 0

    def Peek(self):
        if self.IsEmpty():
            print("Stack Empty! Nothing to peek")
            return None
        print(f"Top Element: {self.stack[-1]}")
        return self.stack[-1]


# ── Test ──
s = Stack(3)
s.Push(10)
s.Push(20)
s.Push(30)
s.Push(40)          # Full
s.Peek()            # 30
s.Pop()
s.Pop()
s.Pop()
s.Pop()             # Empty
print("Is Empty?", s.IsEmpty())