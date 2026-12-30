# 0001 · Two Sum · Easy
# https://leetcode.com/problems/two-sum/
# Pattern: two_pointers

class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in seen:
                return [seen[complement], i]
            seen[n] = i
        return []


test_cases = [
    {"input": ([2, 7, 11, 15], 9),  "expected": [0, 1]},
    {"input": ([3, 2, 4], 6),        "expected": [1, 2]},
    {"input": ([3, 3], 6),           "expected": [0, 1]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
