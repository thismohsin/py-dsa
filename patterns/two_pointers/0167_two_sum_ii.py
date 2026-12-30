# 0167 · Two Sum II - Input Array Is Sorted · Medium
# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
# Pattern: two_pointers

class Solution:
    def twoSum(self, numbers, target):

        # Start pointers at opposite ends.
        left = 0
        right = len(numbers) - 1

        while left < right:

            # Calculate sum of the two pointed values.
            current_sum = numbers[left] + numbers[right]

            if current_sum == target:

                # Return 1-based indices, as required by Two Sum II.
                return [left + 1, right + 1]

            elif current_sum < target:

                # Sum is too small.
                # Move left forward to get a larger value.
                left += 1

            else:

                # Sum is too large.
                # Move right backward to get a smaller value.
                right -= 1

        return [-1, -1]


test_cases = [
    {"input": ([2, 7, 11, 15], 9),  "expected": [1, 2]},
    {"input": ([2, 3, 4], 6),       "expected": [1, 3]},
    {"input": ([-1, 0], -1),        "expected": [1, 2]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
