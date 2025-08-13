# A tree is a hierarchical data structure with a root node and child nodes forming a parent-child relationship.

# Trees are used for hierarchical data representation, searching, and sorting (e.g., binary search trees).

class Node:
    def __init__(self, value):
        self.value = value
        self.children = []

root = Node('Root')
child1 = Node('Child1')
child2 = Node('Child2')

root.children.append(child1)
root.children.append(child2)

print(root.value)
for child in root.children:
    print(" ->", child.value)