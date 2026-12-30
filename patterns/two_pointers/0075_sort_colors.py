# 0075 · Sort Colors · Medium
# https://leetcode.com/problems/sort-colors/
# Pattern: two_pointers
#
# Dutch National Flag (DNF) / Three-Way Partition
#   All 0s come first. All 1s come in the middle. All 2s come last.
#
# RULES:  L = boundary for 0s   M = current scanner   H = boundary for 2s
#   - If nums[M] == 0: swap(L, M), L++, M++
#   - If nums[M] == 1: M++  (leave 1s in middle)
#   - If nums[M] == 2: swap(M, H), H--  (DO NOT M++! item from H is unscanned)
#
# INITIAL STATE
# Index:   0  1  2  3  4  5
# Array:  [2, 0, 2, 1, 1, 0]
#          L
#          M              H
#
# ------------------------------------------------
# STEP 1: nums[M] == 2
# Action: swap(M=0, H=5); H--
#
# Before: [2, 0, 2, 1, 1, 0]   L=0, M=0, H=5
#          L
#          M              H
#
# After:  [0, 0, 2, 1, 1, 2]   L=0, M=0, H=4
#          L
#          M           H
# NOTE: M DOES NOT MOVE. New element at M is 0, still needs checking.
#
# ------------------------------------------------
# STEP 2: nums[M] == 0
# Action: swap(L=0, M=0); L++, M++
#
# Before: [0, 0, 2, 1, 1, 2]   L=0, M=0, H=4
#          L
#          M           H
#
# After:  [0, 0, 2, 1, 1, 2]   L=1, M=1, H=4
#             L
#             M        H
# NOTE: Both L and M move right (self-swap, array unchanged).
#
# ------------------------------------------------
# STEP 3: nums[M] == 0
# Action: swap(L=1, M=1); L++, M++
#
# Before: [0, 0, 2, 1, 1, 2]   L=1, M=1, H=4
#             L
#             M        H
#
# After:  [0, 0, 2, 1, 1, 2]   L=2, M=2, H=4
#                L
#                M     H
# NOTE: Both L and M move right (self-swap, array unchanged).
#
# ------------------------------------------------
# STEP 4: nums[M] == 2
# Action: swap(M=2, H=4); H--
#
# Before: [0, 0, 2, 1, 1, 2]   L=2, M=2, H=4
#                L
#                M     H
#
# After:  [0, 0, 1, 1, 2, 2]   L=2, M=2, H=3
#                L
#                M  H
# NOTE: M DOES NOT MOVE. New element at M is 1, still needs checking.
#
# ------------------------------------------------
# STEP 5: nums[M] == 1
# Action: M++
#
# Before: [0, 0, 1, 1, 2, 2]   L=2, M=2, H=3
#                L
#                M  H
#
# After:  [0, 0, 1, 1, 2, 2]   L=2, M=3, H=3
#                L
#                   M
#                   H
# NOTE: Only M moves right.
#
# ------------------------------------------------
# STEP 6: nums[M] == 1
# Action: M++
#
# Before: [0, 0, 1, 1, 2, 2]   L=2, M=3, H=3
#                L
#                   M
#                   H
#
# After:  [0, 0, 1, 1, 2, 2]   L=2, M=4, H=3
#                L
#                      M
#                   H
# NOTE: M has crossed H. STOP CONDITION: M > H
#
# FINAL ARRAY: [0, 0, 1, 1, 2, 2]
#
# KEY INSIGHT:
#   • L (left) only holds already-scanned items -> safe to M++.
#   • H (right) holds unscanned ?s -> do NOT M++ after swap with H.

class Solution:
    def sortColors(self, nums: list[int]) -> list[int]:
        L = 0                  # Next drop-off index for 0s
        H = len(nums) - 1      # Next drop-off index for 2s
        M = 0                  # Current scanner

        while M <= H:
            if nums[M] == 0:
                nums[L], nums[M] = nums[M], nums[L]
                L += 1
                M += 1         # Item swapped in from L is already scanned
            elif nums[M] == 1:
                M += 1         # 1s sit naturally in the middle
            else:              # nums[M] == 2
                nums[H], nums[M] = nums[M], nums[H]
                H -= 1         # Don't move M; item from H is unscanned
        return nums


def debug_trace(nums):
    L = 0
    H = len(nums) - 1
    M = 0
    step = 0

    def show(label):
        arr = nums[:]
        print(f"{label}: {arr}   L={L}, M={M}, H={H}")

    show("Init ")
    while M <= H:
        step += 1
        val = nums[M]
        if val == 0:
            nums[L], nums[M] = nums[M], nums[L]
            L += 1; M += 1
            show(f"Step {step} (0->swap L,M; L++,M++)")
        elif val == 1:
            M += 1
            show(f"Step {step} (1->M++        )")
        else:
            nums[H], nums[M] = nums[M], nums[H]
            H -= 1
            show(f"Step {step} (2->swap M,H; H--)")
    print(f"DONE: {nums}\n")



test_cases = [
    {"input": ([2, 0, 2, 1, 1, 0],), "expected": [0, 0, 1, 1, 2, 2]},
    {"input": ([2, 0, 1],),           "expected": [0, 1, 2]},
    {"input": ([0],),                 "expected": [0]},
    {"input": ([1, 2, 0],),           "expected": [0, 1, 2]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)

    print("\n--- DEBUG TRACE: [2, 0, 2, 1, 1, 0] ---")
    debug_trace([2, 0, 2, 1, 1, 0])
