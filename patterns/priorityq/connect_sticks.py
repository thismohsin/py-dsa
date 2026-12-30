# 1167 · Minimum Cost to Connect Sticks · Medium
# https://leetcode.com/problems/minimum-cost-to-connect-sticks/
# Pattern: priorityq
#
# ================================================================================
# PROBLEM 6: Minimum Cost to Connect Sticks (LC #1167)
# INPUT:     sticks = [2, 4, 3]   --->   OUTPUT: 14
# INTUITION: Greedy! Sticks merged early get re-added in later merges. Always
#            put ALL sticks in a MIN-HEAP and merge the 2 shortest repeatedly.
# ================================================================================
#
# CODE + INLINE LOGIC:
# --------------------
# import heapq
# def connectSticks(sticks):
#     heapq.heapify(sticks)         # 1. Turn all sticks into a Min-Heap in O(n)
#     cost = 0
#     while len(sticks) > 1:        # 2. Keep merging until 1 big stick remains
#         a = heapq.heappop(sticks) # 3. Pop shortest stick
#         b = heapq.heappop(sticks) # 4. Pop 2nd shortest stick
#         merged = a + b            # 5. Combine them
#         cost += merged            # 6. Add merge cost to total
#         heapq.heappush(sticks, merged) # 7. Put combined stick back in heap
#     return cost
#
# ASCII STAGING (Greedy Min-Heap):
# --------------------------------
# Init:   heapify([2, 4, 3])  -->  [2, 4, 3]     | cost = 0
# Step 1: pop 2 & 3 (sum = 5) -->  push 5: [4, 5]| cost = 0 + 5 = 5
# Step 2: pop 4 & 5 (sum = 9) -->  push 9: [9]   | cost = 5 + 9 = 14
# Loop ends (len == 1)        -->  Return 14
#
# ================================================================================
# BAD ORDER (Merge biggest stick 10 first):
# ================================================================================
# Step 1: Glue (10 + 3) = 13     --> Pay 13
# Step 2: Glue (13 + 2) = 15     --> Pay 15
# Total Cost = 13 + 15 = 28      <-- Why so expensive? Stick 10 got paid TWICE!
#
# ================================================================================
# GOOD ORDER (Always merge the 2 SMALLEST sticks):
# ================================================================================
# Step 1: Glue (2 + 3)  = 5      --> Pay 5
# Step 2: Glue (5 + 10) = 15     --> Pay 15
# Total Cost = 5 + 15 = 20       <-- Stick 10 only got paid ONCE (at the very end)!

import heapq


class Solution:
    def connectSticks(self, sticks):
        heapq.heapify(sticks)
        cost = 0
        while len(sticks) > 1:
            a = heapq.heappop(sticks)
            b = heapq.heappop(sticks)
            merged = a + b
            cost += merged
            heapq.heappush(sticks, merged)
        return cost


test_cases = [
    {"input": ([2, 4, 3],),          "expected": 14},
    {"input": ([1, 8, 3, 5],),       "expected": 30},
    {"input": ([2, 3, 10],),         "expected": 20},
    {"input": ([5],),                "expected": 0},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
