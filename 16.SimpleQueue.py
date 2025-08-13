# A simple queue is a non-thread-safe, straightforward FIFO queue using collections like deque.

# Unlike queue.Queue, a simple queue does not lock resources and is ideal for single-threaded applications.

from queue import Queue

sq = Queue()

sq.put("X")
sq.put("Y")

print("Removed:", sq.get())
print("Removed:", sq.get())



