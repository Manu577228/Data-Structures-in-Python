# A Fenwick Tree is a data structure that efficiently supports prefix sums and updates in O(log n).

# It uses bitwise operations to store cumulative sums in a compact array. 
# Each index stores the sum of a specific range of elements.

class FenwickTree:
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def update(self, idx, delta):
        while idx <= self.n:
            self.bit[idx] += delta
            idx += idx & -idx

    def query(self, idx):
        s = 0
        while idx > 0:
            s += self.bit[idx]
            idx -= idx & -idx
        return s
    
ft = FenwickTree(5)
ft.update(1, 2)
ft.update(2, 4)
ft.update(3, 5)
print(ft.query(3))


        
