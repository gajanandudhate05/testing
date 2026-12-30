def binary_search(arr, target):
  low = 0
  high = len(arr) - 1

  while low <= high:
    mid = (low + high) // 2

    if arr[mid] == target:
      return mid  # Target found
    elif arr[mid] < target:
      low = mid + 1  # Search right half
    else:
      high = mid - 1  # Search left half

  return -1  # Target not found


# Example usage
numbers = [10, 20, 30, 40, 50, 60, 70]
result = binary_search(numbers, 50)

if result != -1:
  print(f"Element found at index {result}")
else:
  print("Element not found")