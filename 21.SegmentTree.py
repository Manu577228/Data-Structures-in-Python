# A Segment Tree is a binary tree used for answering range queries (like sum, min, max) 
# efficiently while allowing updates in logarithmic time.

# It divides the array into segments, stores results for each segment, 
# and merges them for queries. Both building and querying take O(log n).

class SegmentTree:
    def __init__(self,arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self.build(arr, 1, 0, self.n - 1)

    def build(self, arr, node, l, r):
        if l == r:
            self.tree[node] = arr[l]
        else:
            mid = (l + r) // 2
            self.build(arr, 2 * node, l, mid)
            self.build(arr, 2 * node + 1, mid + 1, r)
            self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def query(self, node, l, r, ql, qr):
        if qr < l or ql > r:
            return 0
        if ql <= l and r <= qr:
            return self.tree[node]
        mid = (l + r) // 2
        left_sum = self.query(2 * node, l, mid, ql, qr)
        right_sum = self.query(2 * node + 1, mid + 1, r, ql, qr)
        return left_sum + right_sum
    
arr = [1, 3, 5, 7, 9, 11]
st = SegmentTree(arr)
print(st.query(1, 0, len(arr) -1, 1, 3))



        