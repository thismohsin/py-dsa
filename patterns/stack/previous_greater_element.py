# Previous Greater Element · (PGE) · Monotonic Stack
# Pattern: stack

# ----
# Previous Greater Element (PGE)
#
# Input:  [2, 1, 4, 3]
# Output: [-1, 2, -1, 4]

# Imagine you're standing in a line of people, and each person has a different height.
# Everyone wants to find the FIRST taller person standing to their LEFT.

# Travel LEFT to RIGHT.

# For 2: Nobody is to its left -> -1
# For 1: 2 is taller to its left -> 2
# For 4: 2 and 1 are shorter, so nobody taller -> -1
# For 3: 4 is taller to its left -> 4

# Compare current element with stack top.
# Keep popping while stack top is smaller or equal to current.
# If stack is not empty, top is the nearest greater element.
# Finally, push current element into the stack.

class Solution:
    def previousGreater(self, arr):

        n = len(arr)
        result = [-1] * n
        stack = []

        # LEFT to RIGHT
        for i in range(n):
            curr_element = arr[i]

            # Remove smaller or equal elements
            while len(stack) > 0:
                peek_element = stack[-1]            # value directly, no arr[...]
                if peek_element <= curr_element:
                    stack.pop()
                else:
                    break

            # Nearest greater element to the left
            if len(stack) > 0:
                result[i] = stack[-1]               # value directly, no arr[...]
            else:
                result[i] = -1

            # Push current VALUE into the stack (not index).
            stack.append(curr_element)

        return result


test_cases = [
    {"input": ([2, 1, 4, 3],),    "expected": [-1, 2, -1, 4]},
    {"input": ([1, 2, 3, 4],),    "expected": [-1, -1, -1, -1]},
    {"input": ([4, 3, 2, 1],),    "expected": [-1, 4, 3, 2]},
    {"input": ([4, 2, 5, 1, 3],), "expected": [-1, 4, -1, 5, 5]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
