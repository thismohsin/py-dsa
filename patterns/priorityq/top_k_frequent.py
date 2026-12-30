# 0347 · Top K Frequent Elements · Medium
# https://leetcode.com/problems/top-k-frequent-elements/
# Pattern: priorityq
#
# INPUT:  nums = [1, 1, 1, 2, 2, 3], k = 2   --->   OUTPUT: [1, 2]
#
# 1. INPUT ARRAY:
#    nums = [ 1, 1, 1,   2, 2,   3 ]
#             └───┬───┘  └─┬─┘   └┬┘
#             3 times   2 times  1 time
#
# 2. COUNTER DICTIONARY  { num : freq }:
#    {
#      1 : 3,   # Number 1 appears 3 times  (num = 1, freq = 3)
#      2 : 2,   # Number 2 appears 2 times  (num = 2, freq = 2)
#      3 : 1    # Number 3 appears 1 time   (num = 3, freq = 1)
#    }
#
# 3. FLIPPED INTO HEAP TUPLES  ( freq, num ):
#    We put freq FIRST so heapq sorts by count, not by the number itself:
#    • (3, 1)  -->  freq = 3, num = 1
#    • (2, 2)  -->  freq = 2, num = 2
#    • (1, 3)  -->  freq = 1, num = 3
#
# CODE + INLINE LOGIC:
# --------------------
# import heapq
# from collections import Counter
# def topKFrequent(nums, k):
#     counts = Counter(nums)           # 1. Build {num: freq} map
#     heap = []                        # 2. Min-heap stores (freq, num)
#     for num, freq in counts.items(): # 3. Loop through unique numbers
#         if len(heap) < k:            # 4. Fill VIP club up to size k first
#             heapq.heappush(heap, (freq, num))
#         elif freq > heap[0][0]:      # 5. Higher freq than weakest VIP?
#             heapq.heapreplace(heap, (freq, num)) # 6. Swap them
#     return [num for freq, num in heap] # 7. Extract just the numbers
#
# ASCII STAGING (Counts: {1:3, 2:2, 3:1}, Size-2 Min-Heap):
# ---------------------------------------------------------
# See (freq=3, num=1) --> len < 2     --> [(3, 1)]
# See (freq=2, num=2) --> len < 2     --> [(2, 2), (3, 1)]   # top freq = 2
# See (freq=1, num=3) --> 1 > 2? No   --> [(2, 2), (3, 1)]   # (1, 3) ignored
#                                              ^       ^
#                                       Extract nums -> [2, 1]

import heapq
from collections import Counter

# topkj = we need largest k frequent element, frequency matter
# we need heap of largest value
# we need to remove smallest among the largest in frequent heap = min heap
# while parsing we ignore smallest and keep largest k frequent elements in heap while comparing with smallest minheap root.
class Solution:
    def topKFrequent(self, nums, k):
        counts = Counter(nums)
        heap = []
        for num, freq in counts.items():
            if len(heap) < k:
                heapq.heappush(heap, (freq, num))
            elif freq > heap[0][0]:
                heapq.heapreplace(heap, (freq, num))
        return [num for freq, num in heap]


test_cases = [
    {"input": ([1, 1, 1, 2, 2, 3], 2), "expected": [2, 1]},
    {"input": ([1], 1),                 "expected": [1]},
    {"input": ([1, 2], 2),              "expected": [1, 2]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
