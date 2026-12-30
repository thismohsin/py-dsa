# 0424 · Longest Repeating Character Replacement · Medium
# https://leetcode.com/problems/longest-repeating-character-replacement/
# Pattern: sliding_window
#
# s = "AABABBA",  k = 1
# "AABA" -> Replace B with A -> "AAAA"  Length = 4
# "BABB" -> Replace A with B -> "BBBB"  Length = 4
#
# Valid windows needing <= 1 replacement:
# ['AAB', 'AABA', 'ABA', 'ABB', 'BAB', 'BABB', 'BBA']
#
# INTUITION:
#   A A B A B
#   A A A A A
#       ↑   ↑  <- Replace 2 characters
#
#   Total window length  = 5
#   Most frequent char   = 3 (A)
#   Replacements needed  = 5 - 3 = 2
#
#   Formula: replacements = window_length - max_freq
#   Condition to stay VALID: window_length - max_freq <= k
#
# EXAMPLE: "AAABAAAC", k = 2
#   A = 5, B = 1, C = 1
#   window_length = 7, max_freq = 5
#   replacements = 7 - 5 = 2  <= k  -> VALID
#
# NOTE on char_freq cleanup:
#   We do NOT delete keys when freq hits 0 (e.g. 'B': 0 stays).
#   The condition uses max_freq, not len(char_freq), so stale zeros are harmless.
#
# TRACE TABLE: s = "AABABBA", k = 1
# +-------+----------+------------------+--------------------+----------+-------------------------+--------------------------------------------+---------+
# | right | s[right] | Window [l..r]    | char_freq          | max_freq | Replacements (len - mf) | Action                                     | max_len |
# +-------+----------+------------------+--------------------+----------+-------------------------+--------------------------------------------+---------+
# | 0     | 'A'      | "A"              | {'A': 1}           | 1        | 1 - 1 = 0 <= 1          | Valid                                      | 1       |
# | 1     | 'A'      | "AA"             | {'A': 2}           | 2        | 2 - 2 = 0 <= 1          | Valid                                      | 2       |
# | 2     | 'B'      | "AAB"            | {'A': 2, 'B': 1}   | 2        | 3 - 2 = 1 <= 1          | Valid                                      | 3       |
# | 3     | 'A'      | "AABA"           | {'A': 3, 'B': 1}   | 3        | 4 - 3 = 1 <= 1          | Valid                                      | 4       |
# | 4     | 'B'      | "AABAB"          | {'A': 3, 'B': 2}   | 3        | 5 - 3 = 2 > 1           | Shrink left ('A' out -> {'A':2,'B':2}, l=1)| 4       |
# | 5     | 'B'      | "ABABB"          | {'A': 2, 'B': 3}   | 3        | 5 - 3 = 2 > 1           | Shrink left ('A' out -> {'A':1,'B':3}, l=2)| 4       |
# | 6     | 'A'      | "BABBA"          | {'A': 2, 'B': 3}   | 3        | 5 - 3 = 2 > 1           | Shrink left ('B' out -> {'A':2,'B':2}, l=3)| 4       |
# +-------+----------+------------------+--------------------+----------+-------------------------+--------------------------------------------+---------+


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        left = 0
        right = 0

        char_freq = {}
        max_freq = 0
        max_len = 0

        while right < len(s):

            fast_char = s[right]

            # Expand window
            char_freq[fast_char] = char_freq.get(fast_char, 0) + 1

            # Track max frequency of any single char seen so far
            max_freq = max(max_freq, char_freq[fast_char])

            # Shrink if replacements exceed k
            # replacements = window_length - max_freq_repeating_char
            while (right - left + 1) - max_freq > k:
                slow_char = s[left]
                char_freq[slow_char] -= 1
                # NOTE: intentionally NOT deleting key when freq hits 0
                #       ('B': 0 stays) — condition uses max_freq, not len(char_freq)
                left += 1

            # Update maximum
            max_len = max(max_len, right - left + 1)

            right += 1

        return max_len


test_cases = [
    {"input": ("AABABBA", 1), "expected": 4},
    {"input": ("AAABAAC", 2), "expected": 7},
    {"input": ("ABAB", 2),    "expected": 4},
    {"input": ("AAAA", 0),    "expected": 4},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
