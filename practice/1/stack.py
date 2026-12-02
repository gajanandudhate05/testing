
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Add element
    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node
        print(value, "inserted")

    # Delete element
    def pop(self):
        if self.top is None:
            print("Stack is empty")
        else:
            print("Deleted:", self.top.data)
            self.top = self.top.next

    # Show top element
    def peek(self):
        if self.top is None:
            print("Stack is empty")
        else:
            print("Top element:", self.top.data)

    # Display all elements
    def display(self):
        temp = self.top

        if temp is None:
            print("Stack is empty")
            return

        while temp is not None:
            print(temp.data)
            temp = temp.next


# Create stack object
s = Stack()

s.push(10)
s.push(20)
s.push(30)

print("\nStack elements:")
s.display()

print("\nTop element:")
s.peek()

print("\nPop operation:")
s.pop()

print("\nAfter deleting:")
s.display()
