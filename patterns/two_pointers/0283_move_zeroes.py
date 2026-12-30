#
# INPUT:  nums = [ 0,  1,  0,  3,  12 ]
# OUTPUT: nums = [ 1,  3,  12, 0,  0 ]
#
# POINTER ROLES:
#   • W = Parked on the FIRST 0 (waiting for R to bring a non-zero)
#   • R = Scanner walking left to right
#
# ================================================================================
# STEP 1: R = 0, W = 0  (R hits a 0)
# ================================================================================
# Index:     0     1     2     3     4
# Array:  [  0,    1,    0,    3,   12  ]
#           ^
#          W, R
#
# • Check: Is nums[R] (0) != 0?  NO.
# • Action: W stops & parks on index 0! R moves forward.
#
# ================================================================================
# STEP 2: R = 1, W = 0  (R finds 1 -> SWAP!)
# ================================================================================
# Index:     0     1     2     3     4
# Array:  [  0,    1,    0,    3,   12  ]
#           ^     ^
#           W     R
#
# • Check: Is nums[R] (1) != 0?  YES!
# • Action: Swap nums[W] (0) and nums[R] (1), then W++ (W moves to 1).
# • Array:  [  1,    0,    0,    3,   12  ]
#                   ^
#                   W  <-- W lands right on the next 0!
#
# ================================================================================
# STEP 3: R = 2, W = 1  (R hits another 0)
# ================================================================================
# Index:     0     1     2     3     4
# Array:  [  1,    0,    0,    3,   12  ]
#                   ^     ^
#                   W     R
#
# • Check: Is nums[R] (0) != 0?  NO.
# • Action: W stays parked on index 1! R moves forward.
#
# ================================================================================
# STEP 4: R = 3, W = 1  (R finds 3 -> SWAP!)
# ================================================================================
# Index:     0     1     2     3     4
# Array:  [  1,    0,    0,    3,   12  ]
#                   ^           ^
#                   W           R
#
# • Check: Is nums[R] (3) != 0?  YES!
# • Action: Swap nums[W] (0) and nums[R] (3), then W++ (W moves to 2).
# • Array:  [  1,    3,    0,    0,   12  ]
#                         ^
#                         W  <-- W+1 automatically lands on the next 0!
#
# ================================================================================
# STEP 5: R = 4, W = 2  (R finds 12 -> SWAP!)
# ================================================================================
# Index:     0     1     2     3     4
# Array:  [  1,    3,    0,    0,   12  ]
#                         ^           ^
#                         W           R
#
# • Check: Is nums[R] (12) != 0?  YES!
# • Action: Swap nums[W] (0) and nums[R] (12), then W++ (W moves to 3).
# • Array:  [  1,    3,   12,    0,    0  ]
#                               ^
#                               W
#
# ================================================================================
# DONE! R reaches end of array  -->  Final Array: [ 1, 3, 12, 0, 0 ]
# ========================================================================


# 0283 · Move Zeroes · Easy
# https://leetcode.com/problems/move-zeroes/
# Pattern: two_pointers
#
# ================================================================================
# PROBLEM 4: Move Zeroes (LC #283)
# INPUT:     nums = [0, 1, 0, 3, 12]   --->   OUTPUT: [1, 3, 12, 0, 0]
# INTUITION: 'slow' marks where the next non-zero belongs. 'fast' scans every item.
#            Whenever fast sees non-zero, swap with slow and advance slow.
# ================================================================================
#
# ASCII TRANSITION (S = slow, F = fast):
#   Init:   [ *0*(S,F),  1,   0,   3,   12 ]  F sees 0  -> ignore
#   Step 1: [ *0*(S),   *1*(F), 0, 3,   12 ]  F sees 1  -> swap(S,F) -> [1, 0(S), 0(F), 3, 12]
#   Step 2: [  1,       *0*(S), 0, *3*(F),12] F sees 3  -> swap(S,F) -> [1, 3, 0(S), 0(F), 12]
#   Step 3: [  1,        3,    *0*(S), 0,*12*(F)] F sees 12 -> swap -> [1, 3, 12, 0, 0]
#
# CODE:
# def moveZeroes(nums: list[int]) -> None:
#     slow = 0
#     for fast in range(len(nums)):
#         if nums[fast] != 0:
#             nums[slow], nums[fast] = nums[fast], nums[slow]
#             slow += 1


class Solution:
    def moveZeroes(self, nums: list[int]) -> list[int]:
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1
        return nums


test_cases = [
    {"input": ([0, 1, 0, 3, 12],), "expected": [1, 3, 12, 0, 0]},
    {"input": ([0],),               "expected": [0]},
    {"input": ([1],),               "expected": [1]},
    {"input": ([0, 0, 1],),         "expected": [1, 0, 0]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
