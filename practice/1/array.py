def array_dsa_essentials():
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

    # 1. Single-Pass Largest & Second Largest Element — O(n) Time, O(1) Space
    first = second = float("-inf")
    for num in arr:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num
    print(f"1. Largest: {first}, Second Largest: {second}")

    # 2. In-Place Array Rotation (Right by k steps using Reversal Algorithm) — O(n) Time, O(1) Space
    nums = [1, 2, 3, 4, 5, 6, 7]
    k = 3
    n = len(nums)
    k %= n

    def reverse(sub, left, right):
        while left < right:
            sub[left], sub[right] = sub[right], sub[left]
            left += 1
            right -= 1

    reverse(nums, 0, n - 1)  # Reverse entire array
    reverse(nums, 0, k - 1)  # Reverse first k elements
    reverse(nums, k, n - 1)  # Reverse remaining elements
    print(f"2. Rotated by {k}: {nums}")

    # 3. Kadane's Algorithm (Maximum Subarray Sum) — O(n) Time, O(1) Space
    max_sum = current_sum = arr[0]
    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    print(f"3. Max Subarray Sum (Kadane's): {max_sum}")

    # 4. Two-Sum (Hash Map Lookup) — O(n) Time, O(n) Space
    target = 9
    pair_nums = [2, 7, 11, 15]
    seen = {}
    for idx, val in enumerate(pair_nums):
        complement = target - val
        if complement in seen:
            print(
                f"4. Two-Sum indices for {target}: [{seen[complement]}, {idx}]"
            )
            break
        seen[val] = idx


if __name__ == "__main__":
    array_dsa_essentials()