# 0973 · K Closest Points to Origin · Medium
# https://leetcode.com/problems/k-closest-points-to-origin/
# Pattern: priorityq
#
# ================================================================================
# PROBLEM 5: K Closest Points to Origin (LC #973)
# INPUT:     points = [[3, 0], [6, 1], [3, 2], [10, 0]],  k = 2
#            (Squared distances:  9,     37,     13,     100)
# OUTPUT:    [[3, 0], [3, 2]]   (The 2 closest points, with distances 9 and 13)
#
# INTUITION: Keep a heap of the k SMALLEST distances seen so far.
#            Put the "LARGEST of those smallest" at heap[0] (using -dist_sq)
#            so it sits at the door and gets replaced whenever a closer point arrives.
# ================================================================================
#
# CODE + INLINE LOGIC:
# --------------------
# import heapq
# def kClosest(points, k):
#     heap = []                                   # 1. Stores (-dist_sq, [x, y])
#     for x, y in points:
#         dist = x*x + y*y                        # 2. Squared distance (no sqrt needed)
#         if len(heap) < k:                       # 3. Fill heap with first k points
#             heapq.heappush(heap, (-dist, [x, y]))
#         else:
#             largest_of_smallest = -heap[0][0]   # 4. Translate -(-37) -> 37
#             if dist < largest_of_smallest:      # 5. Closer than largest of smallest?
#                 heapq.heapreplace(heap, (-dist, [x, y])) # 6. Evict heap[0], add new
#     return [point for _, point in heap]         # 7. Extract final k points
#
# ASCII STAGING (Size-2 Max-Heap):
# --------------------------------
# STEP 1: Point [3, 0]  -->  dist = 3² + 0² = 9
#   • Heap has room (0 < 2) -> push (-9, [3, 0])
#   • Internal Heap: [ (-9, [3, 0]) ]
#   • Actual Dists:  [ 9 ]   <-- Top (largest of smallest) = 9
#
# STEP 2: Point [6, 1]  -->  dist = 6² + 1² = 37
#   • Heap has room (1 < 2) -> push (-37, [6, 1])
#   • Internal Heap: [ (-37, [6, 1]),  (-9, [3, 0]) ]
#   • Actual Dists:  [ 37,  9 ]   <-- Top (largest of smallest) = 37 (-37 is most negative!)
#
# STEP 3: Point [3, 2]  -->  dist = 3² + 2² = 13
#   • Heap is FULL (size 2). Compare dist (13) vs largest_of_smallest (37):
#   • Is 13 < 37?  YES! -> Evict (-37, [6, 1]) and insert (-13, [3, 2]).
#   • Internal Heap: [ (-13, [3, 2]),  (-9, [3, 0]) ]
#   • Actual Dists:  [ 13,  9 ]   <-- Top (largest of smallest) is now 13!
#
# STEP 4: Point [10, 0] -->  dist = 10² + 0² = 100
#   • Heap is FULL (size 2). Compare dist (100) vs largest_of_smallest (13):
#   • Is 100 < 13? NO!  -> Ignore.
#   • Internal Heap: [ (-13, [3, 2]),  (-9, [3, 0]) ]
#   • Actual Dists:  [ 13,  9 ]
#
# DONE! Return points from heap  -->  [[3, 2], [3, 0]]

import heapq


class Solution:
    def kClosest(self, points, k):
        heap = []
        for x, y in points:
            dist = x*x + y*y
            if len(heap) < k:
                heapq.heappush(heap, (-dist, [x, y]))
            else:
                largest_of_smallest = -heap[0][0]
                if dist < largest_of_smallest:
                    heapq.heapreplace(heap, (-dist, [x, y]))
        return [point for _, point in heap]


test_cases = [
    {"input": ([[3, 0], [6, 1], [3, 2], [10, 0]], 2), "expected": [[3, 2], [3, 0]]},
    {"input": ([[1, 3], [-2, 2]], 1),                  "expected": [[-2, 2]]},
    {"input": ([[0, 1]], 1),                            "expected": [[0, 1]]},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
