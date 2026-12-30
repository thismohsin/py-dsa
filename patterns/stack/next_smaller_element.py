# Next Smaller Element · (NSE) · Monotonic Stack
# https://leetcode.com/problems/next-greater-element-i/ (same pattern, smaller variant)
# Pattern: stack

# Next Smaller Element to the RIGHT (NSE)
#
# Input:  [4, 2, 5, 1, 3]
# Output: [2, 1, 1, -1, -1]

# Imagine you're standing in a line of people, and each person has a different height.
# Everyone wants to find the FIRST shorter person standing to their RIGHT.

# Travel RIGHT to LEFT.

# For 3: Nobody is to its right -> -1
# For 1: Nobody shorter to its right -> -1
# For 5: 1 is shorter to its right -> 1
# For 2: 1 is shorter to its right -> 1
# For 4: 2 is shorter to its right -> 2

# Compare current element with stack top.
# Keep popping while stack top is greater or equal to current.
# If stack is not empty, top is the nearest smaller element.
# Finally, push current element into the stack.

class Solution:
    def nextSmaller(self, arr):

        n = len(arr)
        result = [-1] * n
        stack = []

        # RIGHT to LEFT
        for i in range(n - 1, -1, -1):
            curr_element = arr[i]

            # Remove greater or equal elements
            while len(stack) > 0:
                peek_element = stack[-1]            # value directly, no arr[...]
                if peek_element >= curr_element:
                    stack.pop()
                else:
                    break

            # Nearest smaller element
            if len(stack) > 0:
                result[i] = stack[-1]               # value directly, no arr[...]
            else:
                result[i] = -1

            # Push current VALUE into the stack (not index).
            stack.append(curr_element)

        return result


test_cases = [
    {"input": ([4, 2, 5, 1, 3],), "expected": [2, 1, 1, -1, -1]},
    {"input": ([1, 2, 3, 4],),    "expected": [-1, -1, -1, -1]},
    {"input": ([4, 3, 2, 1],),    "expected": [3, 2, 1, -1]},
    {"input": ([2, 1, 4, 3],),    "expected": [1, -1, 3, -1]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
