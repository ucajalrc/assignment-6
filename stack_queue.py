"""
Implements Stack and Queue using Python lists as arrays.
"""

class Stack:
    """Stack supporting push, pop, peek, and is_empty."""
    def __init__(self):
        self.data = []

    def push(self, value):
        self.data.append(value)

    def pop(self):
        return self.data.pop() if self.data else None

    def peek(self):
        return self.data[-1] if self.data else None

    def is_empty(self):
        return len(self.data) == 0

class Queue:
    """Queue supporting enqueue, dequeue, peek, and is_empty."""
    def __init__(self):
        self.data = []

    def enqueue(self, value):
        self.data.append(value)

    def dequeue(self):
        # Inefficient for big queues (O(n)); see discussion below.
        return self.data.pop(0) if self.data else None

    def peek(self):
        return self.data[0] if self.data else None

    def is_empty(self):
        return len(self.data) == 0

# Uncomment for demo:
# if __name__ == "__main__":
#     stack = Stack()
#     stack.push(1)
#     stack.push(2)
#     print("Stack pop:", stack.pop())
#     queue = Queue()
#     queue.enqueue(3)
#     queue.enqueue(4)
#     print("Queue dequeue:", queue.dequeue())
