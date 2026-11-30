#operator overloading

class student:
    def __init__(self,marks):
        self.marks=marks

    def __add__(self,other):
        return self.marks+other.marks
s1=student("50")
s2=student("Good")
print("Total: ",s2 + s1)
    

