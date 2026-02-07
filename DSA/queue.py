# Implementing a Queue in Python

# A queue follows FIFO (First In, First Out).

from collections import deque

class Queue:
    def __init__(self):
        self.queue = deque()
    
    def enqueue(self,item):
        self.queue.append(item)

    def dequeue(self):
        if self.queue:
            return self.queue.popleft()
        return "Queue is empty"
    
    def peek(self):
        if self.queue:
            return self.queue[0]
        return "Queue is empty"

q = Queue()
q.enqueue(10)
q.enqueue(20)
print(q.dequeue())  # 10
print(q.peek())