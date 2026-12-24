#3. Write a program to accept array elements from user and perform following operations 
#a. Create Bubble_Sort Function to sort given array 
#b. Create Binary_Search  Function to search any elements in the data set
# Bubble Sort Function

def bubble_sort(arr):

    n = len(arr)

    for i in range(n):
        for j in range(n - i - 1):

            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp

    return arr


# Binary Search Function

def binary_search(arr, key):

    a = 0
    b = len(arr) - 1

    while a <= b:

        mid = (a + b) // 2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            a = mid + 1

        else:
            b = mid - 1

    return -1


# Accept Array Elements

n = int(input("Enter number of Elements: "))

arr = []

for i in range(n):
    x = int(input("Enter Element: "))
    arr.append(x)


print("Original Array:", arr)

# Sorting

bubble_sort(arr)

print("Sorted Array:", arr)


# Searching

key = int(input("Enter element to search: "))

result = binary_search(arr, key)

if result == -1:
    print("Element Not Found")
else:
    print("Element Found at Position:", result + 1)
