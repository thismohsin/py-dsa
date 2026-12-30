# 0344 · Reverse String · Easy
# https://leetcode.com/problems/reverse-string/
# Pattern: two_pointers
#
# ================================================================================
# PROBLEM 1: Reverse String (LC #344)
# INPUT:     s = ["h", "e", "l", "l", "o"]   --->   OUTPUT: ["o", "l", "l", "e", "h"]
# INTUITION: Swap outer characters at L and R, then step both inward until L >= R.
# ================================================================================
#
# ASCII TRANSITION:
#   Step 0: [ *h*,  e,   l,   l,  *o* ]   (L=0, R=4 -> swap 'h' & 'o')
#   Step 1: [  o,  *e*,  l,  *l*,  h  ]   (L=1, R=3 -> swap 'e' & 'l')
#   Step 2: [  o,   l,  *l*,  e,   h  ]   (L=2, R=2 -> L >= R, STOP!)
#
# CODE:
# def reverseString(s: list[str]) -> None:
#     L, R = 0, len(s) - 1
#     while L < R:
#         s[L], s[R] = s[R], s[L]   # Swap outer pair
#         L += 1                    # Move L right
#         R -= 1                    # Move R left


class Solution:
    def reverseString(self, s: list[str]) -> list[str]:
        L, R = 0, len(s) - 1
        while L < R:
            s[L], s[R] = s[R], s[L]   # Swap outer pair
            L += 1                    # Move L right
            R -= 1                    # Move R left
        return s


test_cases = [
    {"input": (["h", "e", "l", "l", "o"],), "expected": ["o", "l", "l", "e", "h"]},
    {"input": (["H", "a", "n", "n", "a", "h"],), "expected": ["h", "a", "n", "n", "a", "H"]},
    {"input": (["a"],), "expected": ["a"]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
