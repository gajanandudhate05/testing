def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True

print(is_sorted([1, 2, 2, 4, 5]))  # True
print(is_sorted([1, 3, 2, 4]))     # False