# 0438 · Find All Anagrams in a String · Medium
# https://leetcode.com/problems/find-all-anagrams-in-a-string/
# Pattern: sliding_window
#
# s = "cbaebabacd",  p = "abc"
# Output: [0, 6]
#
# pattern_count = Counter("abc") -> {'a': 1, 'b': 1, 'c': 1}
#
# FLOW:
#   INITIALIZE
#     -> EXPAND RIGHT
#     -> ADD INCOMING CHARACTER
#     -> SHRINK LEFT
#     -> REMOVE OUTGOING CHARACTER
#     -> COMPARE COUNTERS
#     -> STORE LEFT INDEX IF EQUAL

from collections import Counter


class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:

        # STEP 1: Initialize pattern frequency
        k = len(p)
        pattern_count = Counter(p)

        # STEP 2: Build initial window frequency
        freq = Counter(s[:k])

        left = 0
        right = k - 1

        result = []

        # STEP 3: Check initial window
        if freq == pattern_count:
            result.append(left)

        while right < len(s) - 1:

            # STEP 4: Expand window
            right += 1

            incoming = s[right]
            freq[incoming] += 1

            # STEP 5: Shrink window
            if right - left + 1 > k:

                outgoing = s[left]
                freq[outgoing] -= 1

                if freq[outgoing] == 0:
                    del freq[outgoing]

                left += 1

            # STEP 6: Check anagram
            if right - left + 1 == k:
                if freq == pattern_count:
                    result.append(left)

        return result


test_cases = [
    {"input": ("cbaebabacd", "abc"), "expected": [0, 6]},
    {"input": ("abab", "ab"),        "expected": [0, 1, 2]},
    {"input": ("af", "be"),          "expected": []},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
