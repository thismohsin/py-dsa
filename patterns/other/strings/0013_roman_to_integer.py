# 0013 · Roman to Integer · Easy
# https://leetcode.com/problems/roman-to-integer/
# Pattern: strings

class Solution:
    def romanToInt(self, s):

        # Store the integer value of each Roman character
        values = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        result = 0

        # Compare current character with the next character
        # Stop at second-last character
        for i in range(len(s) - 1):

            current = values[s[i]]
            next_value = values[s[i + 1]]

            # Smaller value before bigger value?
            # Subtract current value
            if current < next_value:
                result -= current

            # Otherwise, add current value
            else:
                result += current

        # Add the last character (it has no next character)
        # The loop processes every character except the last one, because it needs to compare each character with the next one.
        result += values[s[-1]]

        return result


test_cases = [
    {"input": ("I",),    "expected": 1},
    {"input": ("III",),  "expected": 3},
    {"input": ("IV",),   "expected": 4},
    {"input": ("VI",),   "expected": 6},
    {"input": ("XIV",),  "expected": 14},
    {"input": ("MCMXCIV",), "expected": 1994},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
