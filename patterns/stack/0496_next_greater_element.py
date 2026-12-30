# 0496 · Next Greater Element · Easy (Monotonic Stack)
# https://leetcode.com/problems/next-greater-element-i/
# Pattern: stack

# ****
# Next Greater Element / Next Smaller Element (NGE / NSE) using Monotonic Stack.
# Next Greater Element
# Next Smaller Element
# Previous Greater Element
# Previous Smaller Element

# ----
# Example: [2, 1, 4, 3]
#         # [4, 4, -1, -1]

# Imagine you're standing in a line of people, and each person has a different height.
# Everyone wants to find the FIRST taller person standing to their RIGHT.
# Travel RIGHT to LEFT.
# For 3: Nobody is to its right -> -1
# For 4: 3 is shorter, pop it. Nobody taller remains -> -1
# For 1: 4 is taller to its right -> 4
# For 2: 1 is shorter, pop it. 4 is taller to its right -> 4

# Compare current element with stack top.
# Keep popping while stack top is smaller or equal to current. KEEP taller at top
# If stack is not empty, top is the next greater element.
# Finally, push current element into the stack.
#
# FIRST element greater than the current element when moving from left to right (looking to the right).


#  Array:       [2,  1,  4,  3]
#  Index:        0   1   2   3
#  ------------------------------------------------
#  START
#  Stack = []
#  Result = [-1, -1, -1, -1]
#  ------------------------------------------------
#  STEP 1: i = 3, current = 3
#  Stack is empty.
#  No greater element exists on right
#  Result[3] = -1
#  PUSH 3, now 3 is nge on right
#  Stack (bottom -> top):
#  [3]
#  ------------------------------------------------
#  STEP 2: i = 2, current = 4
#  Compare stack top 3 <= 4  -- new element 4 is greater then 3 then pop it (pop and push)
#  POP 3
#  Stack = []
#  No greater element exists on right
#  Result[2] = -1
#  PUSH 4, now 4 is nge on right
#  Stack (bottom -> top):
#  [4]
#  ------------------------------------------------
#  STEP 3: i = 1, current = 1
#  Compare stack top 4 <= 1? new element is smaller then current on stack (no pop but push)
#  NO.
#  4 is greater than 1.
#  Do not POP.
#  Result[1] = 4
#  PUSH 1, next greater element is [4,1T] where top is pointing to 1
#  Stack (bottom -> top):
#  [4, 1]
#  ------------------------------------------------
#  STEP 4: i = 0, current = 2
#  Compare stack top 1 <= 2? # new element is greater then 1 ( pop1 and cannot pop4 and push 2).
#  YES.
#  POP 1
#  Stack:
#  [4]
#  Compare stack top 4 <= 2?
#  NO.
#  4 is greater than 2.
#  Do not POP.
#  Result[0] = 4
#  PUSH 2, next greater element is [4,2T] where top is pointing to 2
#  Stack (bottom -> top):
#  [4, 2]
#  ------------------------------------------------
#  FINAL RESULT
#  Index:   0   1   2   3
#  Input:   2   1   4   3
#  Output:  4   4  -1  -1
class Solution:
    def nextGreater(self, arr): #pop smaller

        n = len(arr)
        result = [-1] * n
        stack = []

        # RIGHT to LEFT
        for i in range(n - 1, -1, -1): #Right to left
            curr_element = arr[i]

            # Remove smaller or equal elements, 7 comes and pop 5, 3, 2. secondary next greater doesnt help
            # REMOVE
            while len(stack) > 0:
                peek_element = stack[-1]        # value directly, no arr[...]
                if peek_element <= curr_element:
                    stack.pop()
                else:
                    break
            # If stack is not empty, top is the next greater element.
            # ANSWER
            if len(stack) > 0:
                result[i] = stack[-1]           # value directly, no arr[...]
            else:
                result[i] = -1

            # Push current VALUE into the stack (not index).
            stack.append(curr_element)

        return result


test_cases = [
    {"input": ([2, 1, 4, 3],), "expected": [4, 4, -1, -1]},
    {"input": ([1, 3, 2, 4],), "expected": [3, 4, 4, -1]},
    {"input": ([4, 3, 2, 1],), "expected": [-1, -1, -1, -1]},
    {"input": ([1, 2, 3, 4],), "expected": [2, 3, 4, -1]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
