# 0739 · Daily Temperatures · Medium
# https://leetcode.com/problems/daily-temperatures/
# Pattern: stack

# Variant of Next Greater Element — but instead of the value,
# we need the DISTANCE to the next warmer day.
# Must store indices (not values) because: result[i] = next_greater_index - i

# Input:  [73, 74, 75, 71, 69, 72, 76, 73]
# Output: [ 1,  1,  4,  2,  1,  1,  0,  0]
#
# For 73 at index 0: next warmer is 74 at index 1 -> wait 1 day
# For 75 at index 2: next warmer is 76 at index 6 -> wait 4 days
# For 73 at index 7: no warmer day -> 0

class Solution:
    def dailyTemperatures(self, temperatures):

        stack = []                         # Store indices of potential warmer days
        result = [0] * len(temperatures)   # Default: no warmer day = 0

        # Traverse RIGHT → LEFT
        for i in range(len(temperatures) - 1, -1, -1):

            curr_element = temperatures[i]

            # POP: Remove days that are NOT warmer than current day
            while len(stack) > 0:

                peek_index = stack[-1]
                peek_value = temperatures[peek_index]

                if peek_value <= curr_element:
                    stack.pop()
                else:
                    break

            # ANSWER: Stack top is the nearest warmer day
            if len(stack) > 0:
                next_greater_index = stack[-1]

                # Calculate how many days we need to wait
                result[i] = next_greater_index - i

            else:
                result[i] = 0

            # PUSH: Current day can be a warmer day for someone on its left
            stack.append(i)

        return result


test_cases = [
    {"input": ([73, 74, 75, 71, 69, 72, 76, 73],), "expected": [1, 1, 4, 2, 1, 1, 0, 0]},
    {"input": ([30, 40, 50, 60],),                  "expected": [1, 1, 1, 0]},
    {"input": ([30, 60, 90],),                       "expected": [1, 1, 0]},
    {"input": ([90, 80, 70, 60],),                   "expected": [0, 0, 0, 0]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
