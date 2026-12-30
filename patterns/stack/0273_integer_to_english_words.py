# 0273 · Integer to English Words · Hard
# https://leetcode.com/problems/integer-to-english-words/
# Pattern: stack (recursive decomposition via convert helper)

# Input: 1234
#
# 1234
#   |
#   +---- 1 Thousand
#   |
#   +---- 234
#           |
#           +---- 2 Hundreds
#           |
#           +---- 34
#                   |
#                   +---- Thirty
#                   |
#                   +---- Four
#
# Final: One Thousand Two Hundred Thirty Four

# It converts a number smaller than 1000 into words.

# 1...19
ones = [ # idx 0 1one 2wo... 19
    "", "One", "Two", "Three", "Four",
    "Five", "Six", "Seven", "Eight", "Nine",
    "Ten", "Eleven", "Twelve", "Thirteen",
    "Fourteen", "Fifteen", "Sixteen",
    "Seventeen", "Eighteen", "Nineteen"
]
# 10 20 30 .. 90
tens = [
    # idx 0 1 2wenty... 19
    "", "", "Twenty", "Thirty", "Forty",
    "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"
]


class Solution:
    ones = ones
    tens = tens

    def _convert(self, num):

        words = []

        # Example: num = 360

        if num >= 100:

            # 360 // 100 = 3
            # ones[3] = Three
            words.append(self.ones[num // 100])

            # Add Hundred
            words.append("Hundred")

            # 360 % 100 = 60
            # Keep only the remaining 60
            num = num % 100

        if num >= 20:

            # 60 // 10 = 6
            # tens[6] = Sixty
            words.append(self.tens[num // 10])

            # 60 % 10 = 0
            num = num % 10

        if num > 0:

            # If anything remains, convert it to words
            words.append(self.ones[num])

        return " ".join(words)

    def numberToWords(self, num):
        if num == 0:
            return "Zero"
        chunks = ["", " Thousand", " Million", " Billion"]
        parts = []
        i = 0
        while num > 0:
            chunk = num % 1000
            if chunk:
                parts.append(self._convert(chunk) + chunks[i])
            num //= 1000
            i += 1
        return " ".join(reversed(parts))


test_cases = [
    {"input": (0,),          "expected": "Zero"},
    {"input": (360,),        "expected": "Three Hundred Sixty"},
    {"input": (1234,),       "expected": "One Thousand Two Hundred Thirty Four"},
    {"input": (1000010,),    "expected": "One Million Ten"},
    {"input": (2147483647,), "expected": "Two Billion One Hundred Forty Seven Million Four Hundred Eighty Three Thousand Six Hundred Forty Seven"},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
