# sliding_window · Fixed Window · Fundamental
# Pattern: sliding_window
#
# A fixed-size window slides one step at a time across the array.
# Right expands first, then left catches up to maintain size k.
#
# nums = [2, 1, 5, 1, 3, 2],  k = 3
# Windows printed: [2,1,5]  [1,5,1]  [5,1,3]  [1,3,2]
#
# INDEX MOVEMENT:
#   start:  left=0, right=k-1=2  -> first window [2,1,5]
#   loop:   right++ first, then if size > k: left++
#           size check: right - left + 1 == k


def fixed_window(nums, k):
    left = 0
    right = k - 1

    # Print the first window before sliding
    print(nums[left:right + 1])

    while right < len(nums) - 1:

        # Expand window
        right += 1

        # Shrink if window size exceeds k
        if right - left + 1 > k:
            left += 1

        # Process valid window
        if right - left + 1 == k:
            print(nums[left:right + 1])


if __name__ == "__main__":
    nums = [2, 1, 5, 1, 3, 2]
    k = 3
    print(f"nums={nums}, k={k}")
    fixed_window(nums, k)
    # Expected:
    # [2, 1, 5]
    # [1, 5, 1]
    # [5, 1, 3]
    # [1, 3, 2]
