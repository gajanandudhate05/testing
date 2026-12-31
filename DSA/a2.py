def linear_search(arr, target):
    # Loop through every element in the array
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Target found, return its index
    return -1  # Target not found


# Example usage
arr = [10, 25, 30, 45, 50]
target = 99  # Worst case: element is not in the array

result = linear_search(arr, target)
print("Index:", result)