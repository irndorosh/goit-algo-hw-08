from functions import get_min_value, get_sum


class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def insert(node, key):
    if node is None:
        return Node(key)

    if key < node.val:
        node.left = insert(node.left, key)
    else:
        node.right = insert(node.right, key)

    return node


root = None
keys = [5, 3, 2, 4, 7, 6, 8]
for key in keys:
    root = insert(root, key)

min_value = get_min_value(root)
print(f"The minimum value in the tree is: {min_value}")

print()
total = get_sum(root)
print(f"The total sum of all nodes in the tree is: {total}")
