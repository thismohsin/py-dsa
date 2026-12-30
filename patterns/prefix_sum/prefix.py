# Prefix Sum
# Pattern: prefix_sum
#
# Formula: prefix[i] = prefix[i - 1] + nums[i]
#
# nums   =  [ 2,  4,  1,  5,  3]
# index     =  0   1   2   3   4
#
# prefix[0] = 2
# prefix[1] = 2 + 4  =  6
# prefix[2] = 6 + 1  =  7
# prefix[3] = 7 + 5  = 12
# prefix[4] = 12 + 3 = 15
#
# prefix =  [ 2,  6,  7, 12, 15]
#
# Range sum formula: sum(L, R) = prefix[R] - prefix[L - 1]
#
# Example: sum(1, 3) = prefix[3] - prefix[0] = 12 - 2 = 10
#          nums[1..3] = 4 + 1 + 5 = 10  ✓
#
# Edge case: sum(0, R) = prefix[R]  (nothing to subtract)

def build_prefix_sum(nums: list[int]) -> list[int]:
    prefix = [0] * len(nums)
    prefix[0] = nums[0]

    for i in range(1, len(nums)):
        # Current running total = previous running total + current number
        prefix[i] = prefix[i - 1] + nums[i]

    return prefix

# index     =  0   1   2   3   4
# nums   =  [ 2,  4,  1,  5,  3]
#                l-1          r
# prefix =  [ 2,  6,  7, 12, 15]
# sum(1,15) l=1 r=15 = 15 - 2 = 13 is equal sum of [4,  1,  5,  3]
def range_sum(prefix: list[int], left: int, right: int) -> int:
    # Edge case: range starts at the very beginning of the array
    if left == 0:
        return prefix[right]

    # Subtract everything before index `left`
    return prefix[right] - prefix[left - 1]


# Pivot Index
# Pattern: prefix_sum
#
# Find the leftmost index where sum of everything strictly LEFT == sum of everything strictly RIGHT.
# Return -1 if no such index exists.
#
# INDEX     :   0     1     2     3     4     5
# ARRAY     :  [1]   [7]   [3]   [6]   [5]   [6]
#
# prefix    :   1     8    11    17    22    28    # left -> right
# suffix    :  28    27    20    17    11     6    # right -> left
#                                  ^
#                            17 == 17  (pivot = 3)
#
# ================================================================================
# TWO APPROACHES
# ================================================================================
#
# APPROACH 1 — Build prefix + suffix arrays, compare at each index
#   prefix[i] == suffix[i]  ->  left sum equals right sum at i
#
# APPROACH 2 — Single pass with running lsum
#   total = sum(arr)
#   rsum  = total - lsum - arr[i]      (everything right of i)
#   if lsum == rsum  ->  pivot found
#   Then add arr[i] to lsum and move on


# APPROACH 1
def pivot_index_v1(arr: list[int]) -> int:
    n = len(arr)
    prefix = [0] * n
    suffix = [0] * n

    # 1. Build prefix sum: prefix[0] = arr[0]
    prefix[0] = arr[0]
    for i in range(1, n):
        prefix[i] = prefix[i - 1] + arr[i]

    # 2. Build suffix sum: suffix[n - 1] = arr[n - 1]
    suffix[n - 1] = arr[n - 1]
    for i in range(n - 2, -1, -1):
        suffix[i] = suffix[i + 1] + arr[i]

    # 3. Compare prefix[i] and suffix[i]
    for i in range(n):
        if prefix[i] == suffix[i]:
            return i

    return -1


# APPROACH 2 — O(n) time, O(1) space
def pivot_index(arr: list[int]) -> int:
    total_sum = sum(arr)
    lsum = 0

    for i, num in enumerate(arr):
        # Calculate right sum excluding current element
        rsum = total_sum - lsum - num

        # Compare left sum and right sum
        if lsum == rsum:
            return i

        # Add current element to lsum for the next iteration
        lsum += num

    return -1



def subarraySumSet(nums, k):

    seen = {0}
    current_sum = 0
    count = 0

    for num in nums:

        current_sum += num
        needed = current_sum - k

        if needed in seen:
            count += 1

        seen.add(current_sum)

    return count


if __name__ == "__main__":
    nums = [2, 4, 1, 5, 3]
    prefix = build_prefix_sum(nums)
    print(f"nums   = {nums}")
    print(f"prefix = {prefix}")
    print()
    nums = [3, 4, 7, -2, 2]
    k = 7
    print(subarray_sum(nums, k))

    cases = [
        (0, 4, 15),   # entire array: 2+4+1+5+3 = 15
        (1, 3, 10),   # 4+1+5 = 10
        (0, 2,  7),   # 2+4+1 = 7
        (2, 4,  9),   # 1+5+3 = 9
        (3, 3,  5),   # single element: 5
    ]
    for left, right, expected in cases:
        result = range_sum(prefix, left, right)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}  range_sum(prefix, {left}, {right}) = {result}  expected={expected}")

     cases = [
            ([1, 7, 3, 6, 5, 6],  3),   # pivot at index 3: left=11, right=11
            ([1, 2, 3],           -1),   # no pivot
            ([2, 1, -1],           0),   # pivot at index 0: left=0, right=0
            ([0, 0, 0, 0],         0),   # first of multiple pivots
            ([1],                  0),   # single element: left=0, right=0
            ([-1, -1, -1, 0, 1, 1], 0), # negative values
        ]

        print("--- pivot_index_v1 (prefix + suffix arrays) ---")
        for arr, expected in cases:
            result = pivot_index_v1(arr)
            status = "PASS" if result == expected else "FAIL"
            print(f"{status}  pivot_index_v1({arr}) = {result}  expected={expected}")

        print("\n--- pivot_index (single pass) ---")
        for arr, expected in cases:
            result = pivot_index(arr)
            status = "PASS" if result == expected else "FAIL"
            print(f"{status}  pivot_index({arr}) = {result}  expected={expected}")
