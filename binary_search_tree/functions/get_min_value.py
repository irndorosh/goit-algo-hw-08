def get_min_value(node):
    if node is None:
        return None

    if node.left is None:
        return node.val

    return get_min_value(node.left)
