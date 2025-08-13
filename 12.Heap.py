# A heap is a specialized binary tree-based data structure that satisfies the heap property — 
# the parent node is either always greater (max heap) or always smaller (min heap) than its children.

# Python provides a heapq module for min heaps by default. This is useful for efficiently getting the smallest element 
# in a collection and maintaining a partially sorted structure.

import heapq

nums = [5, 3, 8, 1, 2]

heapq.heapify(nums)
print("Heap:", nums)

heapq.heappush(nums, 0)
print("After Push", nums)

smallest = heapq.heappop(nums)
print("Popped smallest:", smallest)
print("Heap after Pop:", nums)