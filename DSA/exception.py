# try:
#     num=int(input("Enter a number:"))
#     print(10/num)
# except ValueError:
#     print("Error: please enter valid number.")
# except ZeroDivisionError:
#     print("Error: cannot divide by zero.")




def quicksort(arr):

    if len(arr) <= 1:
        return arr

    pi = arr[0]

    left = []
    right = []

    for i in range(1, len(arr)):

        if arr[i] > pi:
            right.append(arr[i])
        else:
            left.append(arr[i])

    return quicksort(left) + [pi] + quicksort(right)


arr = [28, 17, 44, 5, 10, 81, 11]

print(quicksort(arr))
