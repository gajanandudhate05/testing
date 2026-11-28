class Node:
    def __init__(self, value):
        self.left = None
        self.right = None
        self.data = value


def insert(root, value):
    if root is None:
        return Node(value)

    if root.data == value:
        return root

    if value < root.data:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root


def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Creating BST
root = Node(20)
root.left = Node(15)
root.right = Node(30)
root.left.left = Node(12)
root.left.right = Node(18)

# Inserting new values
root = insert(root, 10)
root = insert(root, 25)
root = insert(root, 35)

# Display BST
print("Inorder traversal:")
inorder(root)