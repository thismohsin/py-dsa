# [  1,    1,    1,    2  ]
#    ^     ^           ^
#   W-1    W           R
#   (1)  (junk!)      (2)

# 0026 · Remove Duplicates from Sorted Array · Easy
# https://leetcode.com/problems/remove-duplicates-from-sorted-array/
# Pattern: two_pointers
#
# INPUT:  nums = [ 1,  1,  2,  3 ]
# OUTPUT: W = 3   (first 3 items are [1, 2, 3])
#
# POINTER ROLES:
#   • R   = Scanner reading left to right
#   • W   = Next slot to overwrite with a new unique number
#   • W-1 = Last unique number we confirmed
#
# ================================================================================
# STEP 1: R = 0, W = 0  (First item is always unique)
# ================================================================================
# Index:     0     1     2     3
# Array:  [  1,    1,    2,    3  ]
#           ^
#          W, R
#
# • Action: Write nums[0] (1) into W=0, then W++ (W becomes 1).
# • Array:  [ 1,  1,  2,  3 ]
#
# ================================================================================
# STEP 2: R = 1, W = 1  (Duplicate seen)
# ================================================================================
# Index:     0     1     2     3
# Array:  [  1,    1,    2,    3  ]
#           ^     ^
#          W-1   W, R
#          (1)   (1)
#
# • Compare R with W-1:  Is nums[1] (1) != nums[0] (1)?  NO (Duplicate!).
# • Action: Skip! W stays at 1.
#
# ================================================================================
# STEP 3: R = 2, W = 1  (New unique number 2 found!)
# ================================================================================
# Index:     0     1     2     3
# Array:  [  1,    1,    2,    3  ]
#           ^     ^     ^
#          W-1    W     R
#          (1)  (slot) (2)
#
# • Compare R with W-1:  Is nums[2] (2) != nums[0] (1)?  YES (New number!).
# • Overwrite W with R:   nums[1] = nums[2]  (Index 1 becomes 2)
# • Advance W:            W moves from 1 to 2.
# • Array:  [ 1,  2,  2,  3 ]
#
# ================================================================================
# STEP 4: R = 3, W = 2  (New unique number 3 found!)
# ================================================================================
# Index:     0     1     2     3
# Array:  [  1,    2,    2,    3  ]
#                 ^     ^     ^
#                W-1    W     R
#                (2)  (slot) (3)
#
# • Compare R with W-1:  Is nums[3] (3) != nums[1] (2)?  YES (New number!).
# • Overwrite W with R:   nums[2] = nums[3]  (Index 2 becomes 3)
# • Advance W:            W moves from 2 to 3.
# • Array:  [ 1,  2,  3,  3 ]
#
# ================================================================================
# DONE! R reaches end of array. Return W = 3  -->  Valid slice: [1, 2, 3]
# ================================================================================


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # W = Next slot index where a new unique number should be written
        # R = Scanner index reading every number from left to right
        W = 0

        for R in range(len(nums)):
            # Case 1: R == 0 -> The very first element is always unique
            # Case 2: nums[R] != nums[W - 1] -> Current number differs from the
            #         last confirmed unique number (which sits at W - 1)
            if R == 0 or nums[R] != nums[W - 1]:
                nums[W] = nums[R]   # Overwrite slot W with the new unique number
                W += 1              # Advance W to the next empty write slot

            # If nums[R] == nums[W - 1], it's a duplicate -> do nothing, R moves on

        # W equals the exact count of unique elements (indices 0 to W - 1)
        return W


test_cases = [
    {"input": ([1, 1, 2, 3],),          "expected": 3},
    {"input": ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4],), "expected": 5},
    {"input": ([1],),                    "expected": 1},
    {"input": ([1, 2],),                 "expected": 2},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
