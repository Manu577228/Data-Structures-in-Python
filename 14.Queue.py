# A queue is a linear data structure following FIFO (First In, First Out) order, 
# where the first element added is the first removed.

# Python’s queue.Queue is thread-safe and supports typical queue operations like enqueue and dequeue.

from collections import deque

q = deque()

q.append("A")
q.append("B")
q.append("C")
print("Queue:", q)

print("Dequeued", q.popleft())
print("After Dequeue:", q)


