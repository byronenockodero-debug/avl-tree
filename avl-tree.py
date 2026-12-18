class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    return node.height if node else 0


def balance_factor(node):
    return height(node.left) - height(node.right) if node else 0


def update_height(node):
    node.height = 1 + max(height(node.left), height(node.right))


def right_rotate(y):
    x = y.left
    y.left = x.right
    x.right = y
    update_height(y)
    update_height(x)
    return x


def left_rotate(x):
    y = x.right
    x.right = y.left
    y.left = x
    update_height(x)
    update_height(y)
    return y


def insert(node, key):
    # 1. normal BST insertion
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node  # duplicates not allowed

    # 2. update height
    update_height(node)

    # 3. check balance
    balance = balance_factor(node)

    # 4. fix imbalance
    if balance > 1 and key < node.left.key:        # LL case
        return right_rotate(node)
    if balance < -1 and key > node.right.key:      # RR case
        return left_rotate(node)
    if balance > 1 and key > node.left.key:        # LR case
        node.left = left_rotate(node.left)
        return right_rotate(node)
    if balance < -1 and key < node.right.key:      # RL case
        node.right = right_rotate(node.right)
        return left_rotate(node)

    return node


def inorder(node):
    return inorder(node.left) + [node.key] + inorder(node.right) if node else []


def preorder(node):
    return [node.key] + preorder(node.left) + preorder(node.right) if node else []


if __name__ == "__main__":
    root = None
    for k in [10, 20, 30, 40, 50, 25]:
        root = insert(root, k)
        print(f"Inserted {k:>2} -> preorder: {preorder(root)}")

    print("Inorder (sorted):", inorder(root))
    print("Root balance factor:", balance_factor(root))