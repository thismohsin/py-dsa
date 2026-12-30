# sliding_window · Variable Window · Fundamental
# Pattern: sliding_window
#
# Variable window: right always expands, left only shrinks when constraint breaks.
# Window size is NOT fixed — it grows and shrinks based on a condition.
#
# TWO PATTERNS for the same problem:
#   Pattern 1: for right in range(len(nums))  -> cleaner
#   Pattern 2: while right < len(nums): ... right += 1  -> explicit


# ============================================================
# PATTERN: Longest Subarray with Sum <= k
# nums = [2, 1, 5, 1, 3, 2],  k = 8  ->  max_len = 3
# ============================================================
#
# def longest_subarray_with_sum_v1(nums, k):
#     """Pattern 1: for-loop expand, while-loop shrink."""
#     left = 0
#     current_sum = 0
#     max_len = 0
#
#     for right in range(len(nums)):
#
#         # Expand window
#         current_sum += nums[right]
#
#         # Shrink while invalid
#         while current_sum > k:
#             current_sum -= nums[left]
#             left += 1
#
#         # Update maximum length
#         max_len = max(max_len, right - left + 1)
#
#     return max_len


# ============================================================
# 1. LONGEST Subarray with Sum <= k
#    -> Shrink while BROKEN (sum > k), measure OUTSIDE loop
# ============================================================

# Array Indices:     0     1     2     3     4     5
# Array Values:    [ 2,    3,    1,    2,    4,    3 ]
# k = 7
# [2,3,1] or [1,2,4] <= 7
# longest_subarray  sum <=7 so we evict element >7 in the inner while loop

# +-------+---------+---------------+-----+---------------------------------+---------------+---------+
#
# | right | nums[r] | Window [l..r] | sum | Inner while (sum > 7)           | Measure?      | max_len |
# +-------+---------+---------------+-----+---------------------------------+---------------+---------+
#
# | 0     | 2       | [2]           | 2   | False                           | Yes (len = 1) | 1       |
# | 1     | 3       | [2, 3]        | 5   | False                           | Yes (len = 2) | 2       |
# | 2     | 1       | [2, 3, 1]     | 6   | False                           | Yes (len = 3) | 3       |
# | 3     | 2       | [2, 3, 1, 2]  | 8   | True -> drop 2 -> [3,1,2] sum=6 | Yes (len = 3) | 3       |
# | 4     | 4       | [3, 1, 2, 4]  | 10  | True -> drop 3 -> [1,2,4] sum=7 | Yes (len = 3) | 3       |
# | 5     | 3       | [1, 2, 4, 3]  | 10  | True -> drop 1,2 -> [4,3] sum=7 | Yes (len = 2) | 3       |
# +-------+---------+---------------+-----+---------------------------------+---------------+---------+

def longest_subarray_with_sum_v2(nums, k):
    """Pattern 2: while-loop expand + explicit right++."""
    left = 0   # slow ptr
    right = 0  # fast ptr

    window_sum = 0
    max_len = 0

    while right < len(nums):

        # Expand window
        window_sum += nums[right]

        # Shrink if window sum exceeds k
        while window_sum > k:
            window_sum -= nums[left]
            left += 1

        # Update maximum length
        max_len = max(max_len, right - left + 1)

        # Move fast pointer
        right += 1

    return max_len


# ============================================================
# 2. SHORTEST Subarray with Sum >= target
#    -> Shrink while GOOD (sum >= target), measure INSIDE loop
# ============================================================

# Array Indices:     0     1     2     3     4     5
# Array Values:    [ 2,    3,    1,    2,    4,    3 ]
# target = 7
# [4, 3] >= 7 (len = 2)
# shortest_subarray sum >= 7 so we keep evicting element while >= 7 in the inner while loop (to make it even shorter)


# ============================================================
# 2. SHORTEST Subarray with Sum >= target
#    -> Shrink while GOOD (sum >= target), measure INSIDE loop
# ============================================================
# ====================================================================================================
# 2. SHORTEST SUBARRAY (sum >= 7) -->  Measure INSIDE while loop (before shrinking breaks valid window)
# ====================================================================================================
# +-------+---------+---------------+-----+--------------------------------------------------+---------+
#
# | right | nums[r] | Window [l..r] | sum | Inner while (sum >= 7): Measure -> Shrink        | min_len |
# +-------+---------+---------------+-----+--------------------------------------------------+---------+
#
# | 0     | 2       | [2]           | 2   | False (skip)                                     | inf     |
# | 1     | 3       | [2, 3]        | 5   | False (skip)                                     | inf     |
# | 2     | 1       | [2, 3, 1]     | 6   | False (skip)                                     | inf     |
# | 3     | 2       | [2, 3, 1, 2]  | 8   | True -> min_len=4 -> drop 2 -> [3,1,2] (sum=6)   | 4       |
# | 4     | 4       | [3, 1, 2, 4]  | 10  | True -> min_len=4 -> drop 3 -> [1,2,4] (sum=7)   | 4       |
# |       |         | [1, 2, 4]     | 7   | True -> min_len=3 -> drop 1 -> [2,4]   (sum=6)   | 3       |
# | 5     | 3       | [2, 4, 3]     | 9   | True -> min_len=3 -> drop 2 -> [4,3]   (sum=7)   | 3  ans  |
# |       |         | [4, 3]        | 7   | True -> min_len=2 -> drop 4 -> [3]     (sum=3)   | 2       |
# +-------+---------+---------------+-----+--------------------------------------------------+---------+

def shortest_subarray_outside(nums, target):
    left = 0
    right = 0
    window_sum = 0
    min_len = float('inf')

    while right < len(nums):
        window_sum += nums[right]

        # Only shrink if removing nums[left] STILL leaves sum >= target!
        while window_sum - nums[left] >= target:
            window_sum -= nums[left]
            left += 1

        # Now we can measure OUTSIDE, just like max_len!
        if window_sum >= target:
            min_len = min(min_len, right - left + 1)

        right += 1

    return min_len if min_len != float('inf') else 0

nums = [2, 3, 1, 2, 4, 3]
k = 7
print("Shortest (sum >= 7):", shortest_subarray(nums, k))   # Output: 2 -> [4, 3]



# ============================================================
# PATTERN: Count Subarrays with Product < k
# Count valid subarrays ending at right: right - left + 1
# (each element from left..right forms a valid subarray ending at right)
# ============================================================

def count_num_subarray_product(nums, k):
    left = 0   # slow ptr
    right = 0  # fast ptr

    window_product = 1
    count = 0

    while right < len(nums):

        # Expand window
        window_product *= nums[right]

        # Shrink if product >= k
        while window_product >= k and left <= right:
            window_product //= nums[left]
            left += 1

        # Count valid subarrays ending at right
        count += right - left + 1

        # Move fast pointer
        right += 1

    return count


if __name__ == "__main__":
    nums = [2, 1, 5, 1, 3, 2]
    k = 8
    print(f"nums={nums}, k={k}")
    print(f"longest sum<=k (v1): {longest_subarray_with_sum_v1(nums, k)}")  # 3
    print(f"longest sum<=k (v2): {longest_subarray_with_sum_v2(nums, k)}")  # 3

    nums2 = [10, 5, 2, 6]
    k2 = 100
    print(f"\nnums={nums2}, k={k2}")
    print(f"count subarrays product<k: {count_num_subarray_product(nums2, k2)}")  # 8
