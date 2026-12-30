# 0295 · Find Median from Data Stream · Hard
# https://leetcode.com/problems/find-median-from-data-stream/
# Pattern: priorityq
#
# ================================================================================
# TWO-HEAP RULES (INVARIANTS) — L = self.left (Max), R = self.right (Min)
# ================================================================================
#   RULE 1 (Order Rule):    -L[0] <= R[0]          (Top of L <= Top of R)
#   RULE 2 (Balance Rule):  |len(L) - len(R)| <= 1 (Sizes differ by AT MOST 1)
#   RULE 3 (Rebalance):     If len(L) > len(R) + 1 --> push(-L.pop()) to R
#                           If len(R) > len(L) + 1 --> push(-R.pop()) to L
#   RULE 4 (Median Read):   len(L) > len(R)  -->  -L[0]          (L has extra)
#                           len(R) > len(L)  -->   R[0]          (R has extra)
#                           len(L) == len(R) -->  (-L[0] + R[0]) / 2.0
# ================================================================================
#
# ASCII (Two Buckets):
#    LEFT BUCKET (small)          |          RIGHT BUCKET (large)
#   Holds the smaller half        |         Holds the larger half
#   Max-Heap: BIGGEST on right    |         Min-Heap: SMALLEST on left
#                                 |
#       [ 1,  2,  5 ]             |             [ 8,  10,  12 ]
#                 ^               |               ^
#          LEFT DOOR (-small[0])  |        RIGHT DOOR (large[0])
#
# • LEFT is a Max-Heap so its largest number always stands at the middle border (LEFT DOOR).
# • RIGHT is a Min-Heap so its smallest number always stands at the middle border (RIGHT DOOR).
# • Any number dropped into LEFT that is too big bounces off LEFT DOOR into RIGHT,
#   and the two buckets rebalance so the middle never drifts.
# • Odd total  -> middle item is the median (read the door of the bigger heap).
# • Even total -> no single middle, so average both doors.
#
# ================================================================================
# STEP-BY-STEP TRACE (addNum sequence: 5, 15, 1, 3)
# ================================================================================
#
# NUMBER 1 arrives: 5
# 1. Drop into LEFT: LEFT: [ 5 ]          | RIGHT: [ ]
# 2. Balance: |1-0| <= 1 (OK)
# 3. MEDIAN (odd=1): LEFT DOOR = 5.0
#
# NUMBER 2 arrives: 15
# 1. Drop into LEFT: LEFT: [ 5, 15 ]      | RIGHT: [ ]   <-- LEFT DOOR = 15
# 2. Balance BROKEN (2 vs 0): kick LEFT DOOR (15) to RIGHT
#    LEFT: [ 5 ]              | RIGHT: [ 15 ]
# 3. MEDIAN (even=2): (5 + 15) / 2 = 10.0
#
# NUMBER 3 arrives: 1
# 1. Drop into LEFT: LEFT: [ 1, 5 ]       | RIGHT: [ 15 ]
# 2. Order: LEFT DOOR(5) <= RIGHT DOOR(15) OK | Balance: |2-1|=1 OK
# 3. MEDIAN (odd=3): LEFT DOOR = 5.0
#
# NUMBER 4 arrives: 3
# 1. Drop into LEFT: LEFT: [ 1, 3, 5 ]   | RIGHT: [ 15 ]  <-- LEFT DOOR = 5
# 2. Balance BROKEN (3 vs 1): kick LEFT DOOR (5) to RIGHT
#    LEFT: [ 1, 3 ]           | RIGHT: [ 5, 15 ]
# 3. MEDIAN (even=4): (3 + 5) / 2 = 4.0
#
# ================================================================================
# DETAILED TRACE (addNum sequence: 5, 15, 1, 20, 3, 2)
# ================================================================================
#
# Call        | L (Max-Heap)   | R (Min-Heap)  | Sizes (L,R) | Action
# ------------+----------------+---------------+-------------+-------------------
# addNum(5)   | [*-5*]         | []            | (1, 0)      | push -5 to L
#             |                |               |             | Median = 5
# addNum(15)  | [*-5*]         | [*15*]        | (1, 1)      | 15 > 5 -> push to R
#             |                |               |             | Median = (5+15)/2=10
# addNum(1)   | [*-5*, -1]     | [*15*]        | (2, 1)      | 1 <= 5 -> push to L
#             |                |               |             | Median = 5
# addNum(20)  | [*-5*, -1]     | [*15*, 20]    | (2, 2)      | 20 > 5 -> push to R
#             |                |               |             | Median = (5+15)/2=10
# addNum(3)   | [*-5*, -1, -3] | [*15*, 20]    | (3, 2)      | 3 <= 5 -> push to L
#             |                |               |             | Median = 5
# addNum(2)   | [*-3*, -2, -1] | [*5*, 15, 20] | (4,2)->(3,3)| 2 <= 5 -> push to L
#             |                |               |             | REBALANCE: len(L)=4 > len(R)+1
#             |                |               |             | kick -L.pop()(5) to R
#             |                |               |             | Median = (3+5)/2 = 4

import heapq


class MedianFinder:
    def __init__(self):
        # L = Left Bucket (Smaller half) -> MAX-HEAP (stored as negative numbers)
        # R = Right Bucket (Larger half) -> MIN-HEAP (stored as positive numbers)
        self.L = []
        self.R = []

    def addNum(self, num: int) -> None:
        # =====================================================================
        # STEP 1: ROUTE TO CORRECT BUCKET (Enforces RULE 1: -L[0] <= R[0])
        # =====================================================================
        # If L is empty, OR num is <= the top of L (-self.L[0]), put in L
        if len(self.L) == 0 or num <= -self.L[0]:
            heapq.heappush(self.L, -num)   # Negate so largest sits at *L[0]*
        else:
            heapq.heappush(self.R, num)    # Keep positive so smallest sits at *R[0]*

        # =====================================================================
        # STEP 2: REBALANCE BUCKETS (Enforces RULE 2 & 3: |len(L) - len(R)| <= 1)
        # =====================================================================
        # Case A: L got 2 elements ahead of R -> move top of L over to R
        if len(self.L) > len(self.R) + 1:
            top_of_L = -heapq.heappop(self.L)   # Pop negative top, flip to positive
            heapq.heappush(self.R, top_of_L)    # Push positive value into R

        # Case B: R got 2 elements ahead of L -> move top of R over to L
        elif len(self.R) > len(self.L) + 1:
            top_of_R = heapq.heappop(self.R)    # Pop positive top from R
            heapq.heappush(self.L, -top_of_R)   # Negate & push into L

    def findMedian(self) -> float:
        # =====================================================================
        # STEP 3: READ MEDIAN FROM TOPS (Enforces RULE 4)
        # =====================================================================
        # Odd count: Whichever bucket has 1 extra item holds the median at index 0
        if len(self.L) > len(self.R):
            return float(-self.L[0])

        if len(self.R) > len(self.L):
            return float(self.R[0])

        # Even count: Both buckets have equal size -> average the two middle tops
        left_mid = -self.L[0]
        right_mid = self.R[0]
        return (left_mid + right_mid) / 2.0


# =============================================================================
# RUN OUR EXACT ASCII TRACE TO VERIFY
# =============================================================================
if __name__ == "__main__":
    mf = MedianFinder()
    stream = [5, 15, 1, 20, 3, 2]

    for num in stream:
        mf.addNum(num)
        print(
            f"addNum({num:2d}) -> "
            f"L={str(mf.L):15s} | "
            f"R={str(mf.R):13s} | "
            f"Median={mf.findMedian()}"
        )
