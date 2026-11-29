# class hello :
#     def do(self):
#         for i in range(5):
#             print("hello", i+1)

# class hi:
#     def do(self):
#         for i in range(5):
#             print("hi", i+1)

# if __name__=='__main':

#     t1=hello()  #object created
#     t2=hi()  #second object created

#     t1.do()   #calling to do function
#     t2.do()  


# create a class with constructor

# class student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
# s1=student("Gajanan",22)
# s2=student("rajesh",20)
# print(s1.name)
# print(s1.age)
# print(s2.name)
# print(s2.age)



#create a object and display

class student:
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("Name:",self.name)
        print("age:",self.age)
        print("course:",self.course)

#create a object
s1=student("gajanan",22,"MCA")

#display data
s1.display()



#exception handling 
try:
    a=10
    b=5
    result=a/b
except:
    print("something went wrong")
print(result)
print("program completed")