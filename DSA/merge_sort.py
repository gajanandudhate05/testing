#1.	Sort the following data using merge sort algorithm 
#[28, 17, 44, 5, 10, 81, 11]
#Display number of partitions and comparisons

# partition_count = 0
# comparison_count = 0

# def merge_sort(arr):
#     global partition_count

#     if len(arr) <= 1:
#         return arr

#     mid = len(arr) // 2

#     partition_count += 1

#     a = merge_sort(arr[:mid])
#     b = merge_sort(arr[mid:])

#     result = []
#     i = 0
#     j = 0

#     while i < len(a) and j < len(b):

#         global comparison_count
#         comparison_count += 1

#         if a[i] <= b[j]:
#             result.append(a[i])
#             i += 1
#         else:
#             result.append(b[j])
#             j += 1

#     while i < len(a):
#         result.append(a[i])
#         i += 1

#     while j < len(b):
#         result.append(b[j])
#         j += 1

#     return result


# data = [28, 17, 44, 5, 10, 81, 11]

# print("Original array:", data)

# result = merge_sort(data)

# print("Sorted array:", result)
# print("Number of Partitions:", partition_count)
# print("Number of Comparisons:", comparison_count)

def marge_array(left,right):
    result[]