# 1004 · Max Consecutive Ones III · Medium
# https://leetcode.com/problems/max-consecutive-ones-iii/
# Pattern: sliding_window
#
# nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0],  k = 2
# Goal: Find the longest window containing at most k zeros (flip them to ones).
#
# No  -- [1, 1, 1, 0, 0]       length 5  (3 zeros, too many)
# Yes -- [0, 0, 1, 1, 1, 1]    length 6  (2 zeros, flip both)
# Flip two zeros -> [1, 1, 1, 1, 1, 1]   length = 6
#
# VARIABLE WINDOW RULE:
#   Expand: count zeros as we include nums[right]
#   Shrink:  while zero_count > k, move left forward (undo zeros from left)
#   Track:   max window size after each valid state


class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:

        left = 0   # slow ptr
        right = 0  # fast ptr

        zero_count = 0
        max_len = 0

        while right < len(nums):

            # Expand window
            if nums[right] == 0:
                zero_count += 1

            # Shrink if zeros exceed k
            while zero_count > k:

                if nums[left] == 0:
                    zero_count -= 1

                left += 1

            # Update maximum length
            max_len = max(max_len, right - left + 1)

            # Move fast pointer
            right += 1

        return max_len


test_cases = [
    {"input": ([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2), "expected": 6},
    {"input": ([0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3), "expected": 10},
    {"input": ([1, 1, 1], 0), "expected": 3},
    {"input": ([0, 0, 0], 0), "expected": 0},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
