# def hello(a):
#     if a==0:
#         return
#     print("hello")
    
#     a=a-1
#     hello(a)
# hello(5)
    








temp=1
def eve(a):
    global temp

    if temp%2==0:
        print("even Number",temp)
    else:
        print("odd number",temp)
    temp=temp+1
    if a==temp:
        return
    
    eve(a)

eve(8)