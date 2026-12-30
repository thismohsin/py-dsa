# 1456 · Maximum Number of Vowels in a Substring of Given Length · Medium
# https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/
# Pattern: sliding_window
#
# s = "abciiidef",  k = 3
#
# INDEX:       0 1 2 3 4 5 6 7 8
# STRING:      a b c i i i d e f
#              L   R
#
# INITIAL WINDOW
# ┌───────────────────────────┐
# │ Window: "abc"             │
# │                           │
# │ a = vowel     -> +1       │
# │ b = consonant -> +0       │
# │ c = consonant -> +0       │
# │                           │
# │ window_count = 1          │
# │ max_count    = 1          │
# └───────────────────────────┘


class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        vowels = "aeiou"

        window_count = 0

        # Calculate initial window
        for i in range(k):
            if s[i] in vowels:
                window_count += 1

        max_count = window_count

        left = 0
        right = k - 1

        while right < len(s) - 1:

            # Expand window
            right += 1

            if s[right] in vowels:
                window_count += 1

            # Shrink window
            if right - left + 1 > k:

                if s[left] in vowels:
                    window_count -= 1

                left += 1

            # Update maximum
            if right - left + 1 == k:
                max_count = max(max_count, window_count)

        return max_count


test_cases = [
    {"input": ("abciiidef", 3), "expected": 3},
    {"input": ("aeiou", 2),     "expected": 2},
    {"input": ("leetcode", 3),  "expected": 2},
    {"input": ("rhythms", 4),   "expected": 0},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
