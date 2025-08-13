# A Deque (double-ended queue) allows adding/removing elements from both ends.

# Imported from collections module. Faster than lists for appending/popping from both ends.

from collections import deque

dq = deque([1, 2, 3])

dq.append(4)
print(dq)

dq.appendleft(0)
print(dq)

dq.pop()
print(dq)

dq.popleft()
print(dq)


