# 0088 · Merge Sorted Array · Easy
# https://leetcode.com/problems/merge-sorted-array/
# Pattern: two_pointers
#
# INPUT:  nums1 = [2, 5, 0, 0], m = 2,  nums2 = [1, 3], n = 2
# OUTPUT: nums1 = [1, 2, 3, 5]
#
# POINTER ROLES:
#   • p1 = Last real number in nums1  (reads right to left)
#   • p2 = Last real number in nums2  (reads right to left)
#   • W  = Write slot at the back of nums1 (fills right to left)
#
# ASCII:
# START:
# Index:    0   1   2   3         0   1
# nums1:  [ 2,  5,  0,  0 ]     [ 1,  3 ]  :nums2
#               ^       ^             ^
#             p1=1     W=3          p2=1
#
# ======================================================================
# STEP 1: Compare nums1[p1=1] (5) vs nums2[p2=1] (3)
# ======================================================================
# • 5 > 3 -> Write 5 into nums1[W=3], then p1-- (to 0), W-- (to 2).
#
# AFTER STEP 1:
# Index:    0   1   2   3         0   1
# nums1:  [ 2,  5,  0,  5 ]     [ 1,  3 ]  :nums2
#           ^       ^                 ^
#         p1=0     W=2              p2=1
#
# ======================================================================
# STEP 2: Compare nums1[p1=0] (2) vs nums2[p2=1] (3)
# ======================================================================
# • 3 > 2 -> Write 3 into nums1[W=2], then p2-- (to 0), W-- (to 1).
#
# AFTER STEP 2:
# Index:    0   1   2   3         0   1
# nums1:  [ 2,  5,  3,  5 ]     [ 1,  3 ]  :nums2
#           ^   ^                 ^
#         p1=0 W=1              p2=0
#
# ======================================================================
# STEP 3: Compare nums1[p1=0] (2) vs nums2[p2=0] (1)
# ======================================================================
# • 2 > 1 -> Write 2 into nums1[W=1], then p1-- (to -1), W-- (to 0).
#
# AFTER STEP 3:
# Index:    0   1   2   3         0   1
# nums1:  [ 2,  2,  3,  5 ]     [ 1,  3 ]  :nums2
#       ^   ^                     ^
#    p1=-1 W=0                  p2=0    <-- Loop 1 stops because p1 < 0!
#
# ======================================================================
# STEP 4 (Loop 2): Copy remaining nums2[p2=0] (1) into nums1[W=0]
# ======================================================================
# • Write 1 into nums1[W=0], then p2-- (to -1), W-- (to -1).
#
# FINAL RESULT:
# Index:    0   1   2   3
# nums1:  [ 1,  2,  3,  5 ]   (Done! Both p1 = -1 and p2 = -1)
#
# KEY INSIGHT:
#   Write from the BACK so we never overwrite nums1's real values before reading them.
#   If nums2 has leftovers -> copy them. If nums1 has leftovers -> already in place.


class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        p1 = m - 1          # Last real number in nums1
        p2 = n - 1          # Last real number in nums2
        W  = m + n - 1      # Last empty slot at the back of nums1

        # While BOTH arrays still have numbers, pick the LARGER one
        while p1 >= 0 and p2 >= 0:
            if nums1[p1] > nums2[p2]:
                nums1[W] = nums1[p1]    # Copy larger number from nums1 to W
                p1 -= 1
            else:
                nums1[W] = nums2[p2]    # Copy larger number from nums2 to W
                p2 -= 1
            W -= 1                      # Move write slot 1 step left

        # If nums2 still has smaller numbers left, copy them over
        # (If nums1 has leftovers, they are ALREADY in the right spot!)
        while p2 >= 0:
            nums1[W] = nums2[p2]
            p2 -= 1
            W -= 1


test_cases = [
    {"input": ([2, 5, 0, 0], 2, [1, 3], 2), "expected": [1, 2, 3, 5]},
    {"input": ([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3), "expected": [1, 2, 2, 3, 5, 6]},
    {"input": ([1], 1, [], 0), "expected": [1]},
    {"input": ([0], 0, [1], 1), "expected": [1]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    sol = Solution()
    for i, tc in enumerate(test_cases, 1):
        nums1, m, nums2, n = tc["input"]
        sol.merge(nums1, m, nums2, n)
        status = "PASS" if nums1 == tc["expected"] else "FAIL"
        print(f"[{status}]  case {i}  got={nums1}  expected={tc['expected']}")
