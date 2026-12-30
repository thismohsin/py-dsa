# 0020 · Valid Parentheses · Easy
# https://leetcode.com/problems/valid-parentheses/
# Pattern: stack

# Read {       Read [       Read (
#
#   +---+        +---+        +---+
#   | { |        | [ |        | ( |
#   +---+        +---+        +---+
#                | { |        | [ |
#                +---+        +---+
#                             | { |
#                             +---+
#
#
# Read )       Read ]       Read }
#
#   +---+        +---+       +-------+
#   | [ |        | { |       | EMPTY |
#   +---+        +---+       +-------+
#   | { |
#   +---+
#
#
# STEP 3: Read '('  -> PUSH
#
# Index:     0    1    2
# Stack:    ['{'  '['  '(']
#                        ^
#                       TOP
# pop(0) vs pop()

class Solution:
    def isValid(self, s):
        stack = []
        for char in s:
            if char == '(' or char == '{' or char == '[':
                stack.append(char)
            else:
                if len(stack) == 0:
                    return False
                last = stack.pop()
                if char == ')' and last != '(':
                    return False
                if char == '}' and last != '{':
                    return False
                if char == ']' and last != '[':
                    return False
        return len(stack) == 0


test_cases = [
    {"input": ("{[]}",),   "expected": True},
    {"input": ("([)]",),   "expected": False},
    {"input": ("((",),     "expected": False},
    {"input": ("",),       "expected": True},
    {"input": ("[]{}()",), "expected": True},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
