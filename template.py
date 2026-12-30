# NNNN · Problem Title · Difficulty
# https://leetcode.com/problems/problem-slug/
# Pattern: pattern_name

class Solution:
    def methodName(self, param):
        pass


test_cases = [
    {"input": (param1,), "expected": result1},
    {"input": (param1,), "expected": result2},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
