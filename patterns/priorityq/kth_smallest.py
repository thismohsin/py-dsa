# 0215v · Kth Smallest Element · Medium
# Pattern: priorityq
#
# ================================================================================
# PROBLEM 2: Kth Smallest Element
# INPUT:     nums = [7, 10, 4, 3, 20, 15], k = 3   --->   OUTPUT: 7
# INTUITION: Flip the VIP rule! Keep a MAX-HEAP (using negative numbers) of size k.
#            The largest of the k small numbers sits at the door to get evicted.
# ================================================================================
#
# CODE + INLINE LOGIC:
# --------------------
# import heapq
# def findKthSmallest(nums, k):
#     heap = [-n for n in nums[:k]]    # 1. Negate first k items to fake a Max-Heap
#     heapq.heapify(heap)              # 2. Largest value (most negative) at heap[0]
#     for n in nums[k:]:               # 3. Check remaining numbers
#         if n < -heap[0]:             # 4. Smaller than largest in our club?
#             heapq.heapreplace(heap, -n) # 5. Evict largest & insert -n
#     return -heap[0]                  # 6. Flip sign back -> Kth smallest!
#
# ASCII STAGING (Size-3 Max-Heap via Negatives):
# ----------------------------------------------
# Init [7,10,4] --> negate & heapify --> [-10, -7, -4]   # Actual: [7,10,4], top = 10
# See 3         --> 3 < 10? Yes      --> [-7, -3, -4]    # 10 evicted, 3 enters (top = 7)
# See 20        --> 20 < 7? No       --> [-7, -3, -4]    # 20 ignored
# See 15        --> 15 < 7? No       --> [-7, -3, -4]    # 15 ignored
#                                          ^
#                                   Return -(-7) = 7

import heapq


class Solution:
    def findKthSmallest(self, nums, k):
        heap = [-n for n in nums[:k]]
        heapq.heapify(heap)
        for n in nums[k:]:
            if n < -heap[0]:
                heapq.heapreplace(heap, -n)
        return -heap[0]


test_cases = [
    {"input": ([7, 10, 4, 3, 20, 15], 3), "expected": 7},
    {"input": ([3, 2, 1, 5, 6, 4], 2),    "expected": 2},
    {"input": ([1], 1),                    "expected": 1},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
