# def greet(n):
#     if n == 0:
#         return

#     print("Hello")
#     greet(n - 1)

# greet(8)

def show(n):
    if n == 6:
        return

    print(n)
    show(n + 1)

show(1)