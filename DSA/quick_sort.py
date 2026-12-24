#2.	Write a program to accept array elements from user and write 
# a quick sort function to sort the array elements   
partition_count = 0
swap_count = 0

def quick_sort(arr):
    global partition_count, swap_count

    if len(arr) <= 1:
        return arr

    pivot = arr[0]
    a = []
    b = []

    partition_count += 1

    for i in range(1, len(arr)):
        if arr[i] < pivot:
            a.append(arr[i])
            swap_count += 1
        else:
            b.append(arr[i])

    return quick_sort(a) + [pivot] + quick_sort(b)


n = int(input("Enter number of Elements: "))
arr = []

for i in range(n):
    x = int(input("Enter Element: "))
    arr.append(x)

print("Original Array:", arr)

result = quick_sort(arr)

print("Sorted Array:", result)
print("Number of Partitions:", partition_count)
print("Number of Swaps:", swap_count)