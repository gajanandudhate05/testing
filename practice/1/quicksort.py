def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


n = int(input("Enter number of elements: "))
arr = []
for i in range(n):
    val = int(input(f"Enter element {i + 1}: "))
    arr.append(val)

print("Original array:", arr)
print("Sorted array:  ", quick_sort(arr))