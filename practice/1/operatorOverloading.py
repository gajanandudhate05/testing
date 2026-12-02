#operator overloading

class student:
    def __init__(self,marks):
        self.marks=marks

    def __add__(self,other):
        return self.marks+other.marks
s1=student("50")
s2=student("Good")
print("Total: ",s2 + s1)
    
#delegate

class engin:
    def start(self):
        print("engin started")

class car:
    def __init__(self):
        self.engin=engin()
    def drive (self):
        self.engin.started
        self.engin = ("car moving")

c=car()
c.engin()