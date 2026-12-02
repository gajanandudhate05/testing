class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
class Tree:
    def __init__(self):
        self.root = None

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    def preorder(self, root):
        if root:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")
# Create nodes
t = Tree()
t.root = Node(10)
t.root.left = Node(20)
t.root.right = Node(30)

t.root.left.left = Node(40)
t.root.left.right = Node(50)
t.root.right.left = Node(60)
t.root.right.right = Node(70)

# Display
print("Inorder:")
t.inorder(t.root)

print("\nPreorder:")
t.preorder(t.root)

print("\nPostorder:")
t.postorder(t.root)