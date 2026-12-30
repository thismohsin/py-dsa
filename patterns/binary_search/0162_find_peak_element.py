# 0162 · Find Peak Element · Medium
# https://leetcode.com/problems/find-peak-element/
# Pattern: binary_search
#
# Unsorted input — any peak is valid.
# We use binary search on the SLOPE, not on sorted values.
# A peak is where nums[mid-1] < nums[mid] > nums[mid+1].
#
# Input: nums = [1, 2, 3, 1]       -> Output: 2  (peak = 3)
# Input: nums = [1, 2, 1, 3, 5, 6, 4] -> Output: 5  (peak = 6, or 1 for peak = 2)
#
# PRE-CHECKS shrink the search to [1..n-2], so mid±1 never go out of bounds.
#
# FOUR SLOPE CASES:
#   1. PEAK     (left < mid > right) -> return mid
#   2. UPHILL   (left < mid < right) -> climb RIGHT (peak ahead)
#   3. DOWNHILL (left > mid > right) -> go LEFT    (passed a summit)
#   4. VALLEY   (left > mid < right) -> go RIGHT   (either side has a peak, pick right)


class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        n = len(nums)

        # PRE-CHECK 1: Single element OR left edge drops immediately -> Index 0 is a Peak
        if n == 1 or nums[0] > nums[1]: # first peak
            return 0

        # PRE-CHECK 2: Right edge rises at the very end -> Last index is a Peak
        if nums[n - 1] > nums[n - 2]: # last peak
            return n - 1

        # Both edges checked -> remaining peak sits inside [1..n-2]
        # Guarantees mid-1 and mid+1 never go out of bounds
        left = 1
        right = n - 2

        while left <= right:
            mid = left + (right - left) // 2

            # 1. PEAK (left < mid > right) -> Standing right on a summit!
            if nums[mid - 1] < nums[mid] and nums[mid] > nums[mid + 1]:
                return mid

            # 2. UPHILL (left < mid < right) -> Still climbing, go RIGHT
            elif nums[mid - 1] < nums[mid] < nums[mid + 1]:
                left = mid + 1

            # 3. DOWNHILL (left > mid > right) -> Passed a summit, go LEFT
            elif nums[mid - 1] > nums[mid] > nums[mid + 1]:
                right = mid - 1

            # 4. VALLEY (left > mid < right) -> Both sides climb up, go RIGHT toward a peak
            elif nums[mid - 1] > nums[mid] and nums[mid] < nums[mid + 1]:
                left = mid + 1

        return -1


test_cases = [
    {"input": ([1, 2, 3, 1],),          "expected": 2},
    {"input": ([1, 2, 1, 3, 5, 6, 4],), "expected": 5},
    {"input": ([1],),                    "expected": 0},
    {"input": ([2, 1],),                 "expected": 0},
    {"input": ([1, 2],),                 "expected": 1},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
