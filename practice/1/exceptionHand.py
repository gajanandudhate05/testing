# try:
#     a=int(input("Enter first Number: "))
#     b=int(input("enter second Number:"))

#     result=a/b
#     print("result",result)

# except ZeroDivisionError:
#     print("you cannot divided by zero")

# except ValueError:
#     print("please enter number only")

# except Exception as e:
    # print("unexpected error:",e)


#module use
#genrate random number
#import random

#num = random.randint(1,100)
# number=[10,20,30,40,50,60]
# random.shuffle(number)
# print(number)

#random password generate

# import random
# password=random.randint(100000,999999)

# print("your OTP is:",password)
# import datetime
# import random
# password = random.randint(1000,9999)
# print(password)


# #import datetime
# now=datetime.datetime.now()
# print(now)

# import datetime
# today=datetime.date.today()
# print("Year is:",today.year)
# print("month is:",today.month)
# print("day is:",today.day)

# calculate the date difference between two date

# import  datetime
# import random

# class student:
#     college = "IMCC"

#     def __init__(self,name):
#         self.name=name
#         self.studentId=random.randint(1000,9999)
#         self.regiDate=datetime.date.today()


#     def display(self):
#         print("student name:",self.name)

# today = datetime.date.today()

# exam_date = datetime.date(2026,12,25)

# difference = exam_date - today

# print("Day Remaining:",difference.days)

# print("today is date :",today)


# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print("Employee:", self.name)
#         print("Salary:", self.salary)


# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         super().__init__(name, salary)
#         self.department = department

#     def display(self):
#         print("Manager:", self.name)
#         print("Department:", self.department)
#         print("Salary:", self._Employee__salary)


# multithreading  


# import threading
# def task1():
#     print("task 1 is running")

# def task2():
#     print("task 2 is running")

# t1=threading.Thread(target=task1)  #create a thread for task1

# t2=threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("main program completed")


#multithreading with time delay


# import threading
# import time
# def download():
#     print("Download started")
#     time.sleep(2)
#     print("Download completed")
# def music():
#     print("music started")
#     time.sleep(2)
#     print("music completed")

# t1=threading.Thread(target=download)  #create a thread and tell the thread which function it should execute
# t2=threading.Thread(target=music)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("all tasks finished")

