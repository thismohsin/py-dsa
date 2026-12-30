# 0125 · Valid Palindrome · Easy
# https://leetcode.com/problems/valid-palindrome/
# Pattern: two_pointers
#
# ================================================================================
# PROBLEM 2: Valid Palindrome (LC #125)
# INPUT:     s = "A man, a plan, a canal: Panama"   --->   OUTPUT: True
# INTUITION: Move L and R inward, skipping non-alphanumeric chars. Compare lowercase.
# ================================================================================
#
# ASCII TRANSITION ("A man...Panama"):
#   Start:   *A* man, ... Panam*a*   -> 'a' == 'a' (Match! L++, R--)
#   Next:    A* *man, ... Pana*m*a   -> L hits space -> skip L++ -> 'm' == 'm' (Match!)
#   ...continues until L >= R -> Return True
#
# CODE:
# def isPalindrome(s: str) -> bool:
#     L, R = 0, len(s) - 1
#     while L < R:
#         while L < R and not s[L].isalnum(): L += 1   # Skip junk on left
#         while L < R and not s[R].isalnum(): R -= 1   # Skip junk on right
#         if s[L].lower() != s[R].lower():             # Mismatch found
#             return False
#         L += 1
#         R -= 1
#     return True


class Solution:
    def isPalindrome(self, s: str) -> bool:
        L, R = 0, len(s) - 1
        while L < R:
            while L < R and not s[L].isalnum(): L += 1   # Skip junk on left
            while L < R and not s[R].isalnum(): R -= 1   # Skip junk on right
            if s[L].lower() != s[R].lower():             # Mismatch found
                return False
            L += 1
            R -= 1
        return True


test_cases = [
    {"input": ("A man, a plan, a canal: Panama",), "expected": True},
    {"input": ("race a car",),                      "expected": False},
    {"input": (" ",),                               "expected": True},
    {"input": ("Was it a car or a cat I saw?",),    "expected": True},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
