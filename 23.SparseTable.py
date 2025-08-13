# A Sparse Table is a data structure used for answering static range queries (like min/max) 
# in O(1) after O(n log n) preprocessing.

# It precomputes answers for overlapping ranges of power-of-two lengths 
# and uses them to answer queries without recalculating.

import math

class SparseTable:
    def __init__(self, arr):
        self.n = len(arr)
        self.LOG = math.floor(math.log2(self.n)) + 1
        self.st = [[0] * self.n for _ in range(self.LOG)]
        self.build(arr)

    def build(self, arr):
        for i in range(self.n):
            self.st[0][i] = arr[i]
        j = 1
        while(1 << j) <= self.n:
            i = 0
            while i + (1 << j) <= self.n:
                self.st[j][i] = min(
                    self.st[j - 1][i],
                    self.st[j - 1][i + (1 << (j - 1))]
                ) 
                i += 1
            j += 1

    def query(self, L, R):
        j = int(math.log(R - L + 1))
        return min(
            self.st[j][L],
            self.st[j][R - (1 << j) + 1]
        )
    
arr = [1, 3, 2, 7, 9, 11]
st = SparseTable(arr)
print(st.query(1, 4))
        
