# A LIFO queue is a stack-like structure where the last element added is the first removed.

# Using queue.LifoQueue, Python offers a thread-safe stack implementation.

from queue import LifoQueue

lq = LifoQueue()

lq.put(1)
lq.put(2)
lq.put(3)

print("Popped:", lq.get())
print("Popped:", lq.get())



