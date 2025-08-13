# Counter is a dictionary subclass that counts hashable objects.

# Imported from collections, it counts occurrences of elements in an iterable.

from collections import Counter

cnt = Counter([1, 2, 2, 3, 3, 3])

print(cnt)

print(cnt[2])