arr = [10, 20, 30, 40, 50]

new_arr = []

for i in range(len(arr)-1, -1, -1):
    new_arr.append(arr[i])

print(new_arr)