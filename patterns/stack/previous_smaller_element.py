# Previous Smaller Element · (PSE) · Monotonic Stack
# Pattern: stack

# ----
# Previous Smaller Element (PSE)
#
# Input:  [4, 2, 5, 1, 3]
# Output: [-1, -1, 2, -1, 1]

# Imagine people standing in a line, each with a different height.
# Everyone wants to find the FIRST shorter person standing to their LEFT.

# Travel LEFT to RIGHT.

# For 4: Nobody to its left -> -1
# For 2: 4 is taller, so nobody shorter -> -1
# For 5: 2 is shorter to its left -> 2
# For 1: Nobody shorter to its left -> -1
# For 3: 1 is shorter to its left -> 1

# Compare current element with stack top.
# Keep popping while stack top is greater or equal to current.
# If stack is not empty, top is the nearest smaller element.
# Finally, push current element into stack.

class Solution:
    def previousSmaller(self, arr):

        n = len(arr)
        result = [-1] * n
        stack = []

        # LEFT to RIGHT
        for i in range(n):
            curr_element = arr[i]

            # Remove greater or equal elements
            while len(stack) > 0:
                peek_element = stack[-1]            # value directly, no arr[...]
                if peek_element >= curr_element:
                    stack.pop()
                else:
                    break

            # Nearest smaller element to the left
            if len(stack) > 0:
                result[i] = stack[-1]               # value directly, no arr[...]
            else:
                result[i] = -1

            # Push current VALUE into the stack (not index).
            stack.append(curr_element)

        return result


test_cases = [
    {"input": ([4, 2, 5, 1, 3],), "expected": [-1, -1, 2, -1, 1]},
    {"input": ([1, 2, 3, 4],),    "expected": [-1, 1, 2, 3]},
    {"input": ([4, 3, 2, 1],),    "expected": [-1, -1, -1, -1]},
    {"input": ([2, 1, 4, 3],),    "expected": [-1, -1, 1, 1]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
