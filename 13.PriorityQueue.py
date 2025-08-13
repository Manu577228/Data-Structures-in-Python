# A priority queue retrieves elements based on their priority rather than the order they were added. 
# Higher priority items are dequeued before lower priority ones.

# In Python, we can use heapq or queue.PriorityQueue for priority queues. 
# Priority is determined by sorting keys — smallest number = highest priority in min-based implementations.

import heapq

pq = []
heapq.heappush(pq, (2, "task B"))
heapq.heappush(pq, (1, "task A"))
heapq.heappush(pq, (3, "task C"))
               

print("PriorityQueue:", pq)

while pq:
    priority, task = heapq.heappop(pq)
    print(f"Processing {task} with priority {priority}")
