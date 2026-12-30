# 0904 · Fruit Into Baskets · Medium
# https://leetcode.com/problems/fruit-into-baskets/
# Pattern: sliding_window
#
# Each basket holds only one fruit type (2 baskets total).
# Find the max consecutive fruits collectible with at most 2 distinct types.
#
# fruits = [1, 2, 1, 2, 3]
# [1, 2, 1, 2]  -> 2 types, length 4  ✓
# [1, 2, 3]     -> 3 types             ✗
# [2, 3]        -> 2 types, length 2   ✓
# max = 4
#
# VARIABLE WINDOW RULE: distinct <= 2
#   freq = {1: 2, 2: 2}           -> distinct = 2, sum = 4  VALID
#   freq = {1: 2, 2: 2, 3: 1}     -> distinct = 3           SHRINK
#   Delete key when freq hits 0 (unlike LC 424 — here len(freq) IS the condition)


class Solution:
    def totalFruit(self, fruits: list[int]) -> int:

        left = 0
        right = 0

        fruit_type = 2
        max_count_fruits = 0

        freq = {}

        while right < len(fruits):

            # STEP 1: Expand window
            fast_char = fruits[right]

            # STEP 2: Add incoming fruit
            freq[fast_char] = freq.get(fast_char, 0) + 1

            # STEP 3: Shrink if distinct fruit types > 2
            while len(freq) > fruit_type:

                slow_char = fruits[left]

                freq[slow_char] -= 1

                if freq[slow_char] == 0:
                    del freq[slow_char]

                left += 1

            # STEP 4: Update maximum window length
            max_count_fruits = max(max_count_fruits, right - left + 1)

            # STEP 5: Move right
            right += 1

        return max_count_fruits


test_cases = [
    {"input": ([1, 2, 1, 2, 3],),    "expected": 4},
    {"input": ([1, 2, 3, 2, 2],),    "expected": 4},
    {"input": ([3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4],), "expected": 5},
    {"input": ([1, 1, 1, 1],),       "expected": 4},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
