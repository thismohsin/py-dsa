# 0215 · Kth Largest Element in an Array · Medium
# https://leetcode.com/problems/kth-largest-element-in-an-array/
# Pattern: priorityq
#
# ================================================================================
# PROBLEM 1: Kth Largest Element (LC #215)
# INPUT:     nums = [3, 2, 1, 5, 6, 4], k = 2   --->   OUTPUT: 5
# INTUITION: Keep a VIP club of size k using a MIN-HEAP. The weakest VIP sits at
#            the door (heap[0]). Anyone stronger kicks the weakest one out.
# ================================================================================
#
# CODE + INLINE LOGIC:
# --------------------
# import heapq
# def findKthLargest(nums, k):
#     heap = nums[:k]                  # 1. Take first k items as our initial VIP club
#     heapq.heapify(heap)              # 2. Min-heap puts weakest VIP at heap[0]
#     for n in nums[k:]:               # 3. Check remaining candidates
#         if n > heap[0]:              # 4. Stronger than weakest VIP?
#             heapq.heapreplace(heap, n) # 5. Kick out heap[0] & add n
#     return heap[0]                   # 6. Weakest of top k = Kth largest

import heapq


class Solution:
    def findKthLargest(self, nums, k):
        heap = nums[:k]
        heapq.heapify(heap)
        for n in nums[k:]:
            if n > heap[0]:
                heapq.heapreplace(heap, n)
        return heap[0]


test_cases = [
    {"input": ([3, 2, 1, 5, 6, 4], 2), "expected": 5},
    {"input": ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), "expected": 4},
    {"input": ([1], 1), "expected": 1},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
