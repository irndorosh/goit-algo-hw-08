def get_sum(node):
    if node is None:
        return 0

    left_sum = get_sum(node.left)
    right_sum = get_sum(node.right)

    return node.val + left_sum + right_sum
