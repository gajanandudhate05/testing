def linear_search(arr, target):
  for i in range(len(arr)):
    if arr[i] == target:
      return i  # Return the index where target is found
  return -1  # Return -1 if not found


# Example usage
numbers = [10, 25, 4, 18, 7]
result = linear_search(numbers, 18)

if result != -1:
  print(f"Element found at index {result}")
else:
  print("Element not found")