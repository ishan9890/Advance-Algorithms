# ── Part 1: Linear Queue Spooler (has the limitation)
# ── Part 2: Circular Queue Spooler (fixes the waste)

print("=" * 45)
print("   PART 1: Linear Queue Printer Spooler")
print("=" * 45)

class LinearSpooler:
    def __init__(self, size):
        self.queue = [None] * size
        self.size = size
        self.front = -1
        self.rear = -1

    def isEmpty(self):  return self.front == -1
    def isFull(self):   return self.rear == self.size - 1

    def addJob(self, job):
        if self.isFull():
            print(f"  Spooler Full! '{job}' rejected (wasted slots at front!)")
        else:
            if self.front == -1: self.front = 0
            self.rear += 1
            self.queue[self.rear] = job
            print(f"  Job Added : {job}")

    def printJob(self):
        if self.isEmpty():
            print("  No jobs to print.")
            return
        job = self.queue[self.front]
        self.queue[self.front] = None
        if self.front == self.rear: self.front = self.rear = -1
        else: self.front += 1
        print(f"  Printing  : {job}")


spooler = LinearSpooler(5)
for i in range(1, 4):
    spooler.addJob(f"Student{i}_Doc.pdf")

spooler.printJob()   # Frees slot 0 — but it can't be reused!
spooler.printJob()   # Frees slot 1 — wasted again

spooler.addJob("Student4_Doc.pdf")
spooler.addJob("Student5_Doc.pdf")
spooler.addJob("Student6_Doc.pdf")   # Rejected — rear is at end!


print("\n" + "=" * 45)
print("   PART 2: Circular Queue Spooler (Fixed!)")
print("=" * 45)

class CircularSpooler:
    def __init__(self, size):
        self.queue = [None] * size
        self.size = size
        self.front = -1
        self.rear = -1

    def isEmpty(self):  return self.front == -1
    def isFull(self):   return (self.rear + 1) % self.size == self.front

    def addJob(self, job):
        if self.isFull():
            print(f"  Spooler Full! '{job}' rejected")
        else:
            if self.front == -1: self.front = 0
            self.rear = (self.rear + 1) % self.size
            self.queue[self.rear] = job
            print(f"  Job Added : {job}")

    def printJob(self):
        if self.isEmpty():
            print("  No jobs to print.")
            return
        job = self.queue[self.front]
        self.queue[self.front] = None
        if self.front == self.rear: self.front = self.rear = -1
        else: self.front = (self.front + 1) % self.size
        print(f"  Printing  : {job}")


cspooler = CircularSpooler(5)
for i in range(1, 4):
    cspooler.addJob(f"Student{i}_Doc.pdf")

cspooler.printJob()   # Slot freed — and REUSED by wrap-around
cspooler.printJob()

cspooler.addJob("Student4_Doc.pdf")
cspooler.addJob("Student5_Doc.pdf")
cspooler.addJob("Student6_Doc.pdf")   # Wraps around — slot reused!