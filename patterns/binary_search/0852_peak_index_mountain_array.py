# 0852 · Peak Index in a Mountain Array · Medium
# https://leetcode.com/problems/peak-index-in-a-mountain-array/
# Pattern: binary_search
#
# Guaranteed mountain shape: strictly increases then strictly decreases.
# Peak is guaranteed inside [1..n-2], so mid±1 never go out of bounds.
#
# Example 1: [0, 1, 0]       -> 1
# Example 2: [0, 2, 1, 0]    -> 1
# Example 3: [0, 10, 5, 2]   -> 1
#
# DECISION TREE:
#                        START LOOP (L=1, R=n-2)
#                                    |
#                   # 1. PEAK: Left < Mid AND Mid > Right ?
#                          /                        \
#                        YES                         NO
#                         |                           |
#                    RETURN mid          # 2. UPHILL: Left < Mid AND Mid < Right ?
#                                               /                        \
#                                             YES                         NO
#                                              |                           |
#                                      # 2. UPHILL CLIMB           # 3. DOWNHILL CLIMB
#                                      L = M + 1                   R = M - 1
#                                      [Eliminate Left]            [Eliminate Right]
#
# ======================================================================
# TRACE 1: [1, 3, 5, 7, 9, 4, 2]  -> Peak at index 4
#
# ITERATION 1: L=1, M=3, R=5
#   # 1. PEAK: 5 < 7 > 4? NO
#   # 2. UPHILL: 5 < 7 < 9? YES -> L = M+1 = 4  [Eliminate: 3,5,7]
#
# ITERATION 2: L=4, M=4, R=5
#   # 1. PEAK: 7 < 9 > 4? YES -> RETURN 4
#
# ======================================================================
# TRACE 2: [2, 10, 8, 6, 5, 3, 1]  -> Peak at index 1
#
# ITERATION 1: L=1, M=3, R=5
#   # 1. PEAK: 8 < 6 > 5? NO
#   # 2. UPHILL: 8 < 6 < 5? NO
#   # 3. DOWNHILL: 8 > 6 > 5? YES -> R = M-1 = 2  [Eliminate: 6,5,3]
#
# ITERATION 2: L=1, M=1, R=2
#   # 1. PEAK: 2 < 10 > 8? YES -> RETURN 1


class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        # Peak is guaranteed inside [1..len(arr)-2], so mid±1 never go out of bounds
        left = 1
        right = len(arr) - 2

        while left <= right:
            mid = left + (right - left) // 2

            # 1. PEAK (left < mid > right) -> Standing right on the summit!
            if arr[mid - 1] < arr[mid] and arr[mid] > arr[mid + 1]:
                return mid

            # 2. UPHILL CLIMB (left < mid < right) -> Still climbing, go RIGHT
            elif arr[mid - 1] < arr[mid] and arr[mid] < arr[mid + 1]:
                left = mid + 1

            # 3. DOWNHILL CLIMB (left > mid > right) -> Passed summit, go LEFT
            elif arr[mid - 1] > arr[mid] and arr[mid] > arr[mid + 1]:
                right = mid - 1

        return -1


test_cases = [
    {"input": ([0, 1, 0],),          "expected": 1},
    {"input": ([0, 2, 1, 0],),       "expected": 1},
    {"input": ([0, 10, 5, 2],),      "expected": 1},
    {"input": ([1, 3, 5, 7, 9, 4, 2],), "expected": 4},
    {"input": ([2, 10, 8, 6, 5, 3, 1],), "expected": 1},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
