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



# #create a object and display

# class student:
#     def __init__(self,name,age,course):
#         self.name = name
#         self.age = age
#         self.course = course

#     def display(self):
#         print("Name:",self.name)
#         print("age:",self.age)
#         print("course:",self.course)

# #create a object
# s1=student("gajanan",22,"MCA")

# #display data
# s1.display()



#exception handling 
# class Division(Exception):
#     pass
# try:
#     print("program Started")
#     a=int(input("enter a first number"))
#     b=int(input("enter a second number"))
#     if b % 2 != 0:
#         raise Division("Cannot divide by odd number")
#     result=a/b
# except Division as e:
#     print("Error:", e)
    
# except ZeroDivisionError as e:
#     print("Error",e)
# else:
#     print("a",a)
#         # b=2
#     print("result",result)
# finally:
#     print("program completed")

class product:
    def __init__(self,pid,pname,pqualiy):
