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

def search(root, value):
    if (root == None):
        print("element not found",end="\n")
        return
    if (root.data == value):
        print("element found",end="\n")
        return
    if(root.data>value):
        search(root.left,value)
    else:
        search(root.right,value)
    return root

def delete(root,value):
    if(root==None):
        return root
    if(root.data>value):
        delete (root.left,value)
    if(root.data<value):
        delete(root.right,value)
    else:
        if(root.left==None):
            return root.right
        if(root.right==None):
            return root.left
        else:
            succ=get_successor(root)
            root.data=succ.data
            delete(succ,succ.data)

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

delete(root,40)
print("\n")
inorder(root)
search(root,18)
search(root,100)