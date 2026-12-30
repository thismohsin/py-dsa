# 0150 · Evaluate Reverse Polish Notation · Medium
# https://leetcode.com/problems/evaluate-reverse-polish-notation/
# Pattern: stack

# Input: ["2", "1", "+", "3", "*"]
#
# Expression:
#
# (2 + 1) * 3
#
# ASCII:
#
#   2       1       +       3       *
#   |       |       |       |       |
#  PUSH    PUSH    POP     PUSH    POP
#
# Stack:
# [2] -> [2,1] -> [3] -> [3,3] -> [9]
#
# Output: 9

class Solution:
    def evalRPN(self, tokens):

        # Stack stores numbers and intermediate results.
        stack = []

        for token in tokens:

            # Case 1: Token is an operator.
            if token in "+-*/":

                # IMPORTANT:
                # First popped value is the RIGHT operand.
                right = stack.pop()

                # Second popped value is the LEFT operand.
                left = stack.pop()

                # Perform the requested operation.
                if token == "+":
                    result = left + right

                elif token == "-":
                    result = left - right

                elif token == "*":
                    result = left * right

                else:
                    # RPN commonly requires truncation toward zero.
                    result = int(left / right)

                # Store the calculated result.
                stack.append(result) #***

            # Case 2: Token is a number.
            else:
                stack.append(int(token))

        # Only one result remains.
        return stack.pop()


test_cases = [
    {"input": (["2", "1", "+", "3", "*"],),  "expected": 9},
    {"input": (["4", "13", "5", "/", "+"],), "expected": 6},
    {"input": (["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"],), "expected": 22},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
