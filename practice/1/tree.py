class node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None

class bst:
    def __init__(self):
        self.root=None


    def insert(self,new_node):
        new_node=node(new_node)
        if self.root is None:
            self.root=new_node
            return


            current=self.root
    




btree=bst()
btree.insert(22)
print(btree.root)

