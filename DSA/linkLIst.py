# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# class linkList:
#     def __init__(self):
#         self.head=None

#     def insert_beginning(self,data):
#         new_node = DNode(data)
#         new_node.next = self.head
#         if self.head:
#             self



# n1=Node(30)
# n2=Node(40)
# n3=Node(50)

class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_beginning(self, data):
        new_node = DNode(data)
        new_node.next = self.head
        if self.head:
            self.head.prev = new_node
        self.head = new_node

    def display_forward(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")


    


