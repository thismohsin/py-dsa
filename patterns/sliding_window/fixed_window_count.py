# sliding_window · Fixed Window Count (Even Numbers) · Fundamental
# Pattern: sliding_window
#
# Count even numbers in every window of size k.
# Same slide trick: add contribution of new right, subtract contribution of dropped left.
#
# nums = [2, 1, 4, 3, 6, 5],  k = 3
# [2, 1, 4]  -> 2 even numbers
# [1, 4, 3]  -> 1 even number
# [4, 3, 6]  -> 2 even numbers
# [3, 6, 5]  -> 1 even number


def count_even(nums, k):

    window_count = 0

    # Calculate initial window count
    for i in range(k):
        if nums[i] % 2 == 0:
            window_count += 1

    left = 0
    right = k - 1

    result = [window_count]

    while right < len(nums) - 1:

        # Expand window
        right += 1

        if nums[right] % 2 == 0:
            window_count += 1

        # Shrink window
        if right - left + 1 > k:

            if nums[left] % 2 == 0:
                window_count -= 1
                left += 1
            else:
                left += 1

        # Process valid window
        if right - left + 1 == k:
            result.append(window_count)

    return result


if __name__ == "__main__":
    nums = [2, 1, 4, 3, 6, 5]
    k = 3
    print(f"nums={nums}, k={k}")
    result = count_even(nums, k)
    print(f"even counts: {result}")  # Expected: [2, 1, 2, 1]
