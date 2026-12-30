# heapq · heapify (build min-heap in-place) · Fundamental
# Pattern: priorityq
#
# heapq.heapify() — O(n) bottom-up sift-down
# Start from last non-leaf (n//2 - 1), work backward to 0.
# Each node sinks until parent <= both children.
#
# ========================================================================
# STAGE 0: Start (Raw Array -> Complete Tree)
# ========================================================================
# Array:  [ 9,   4,   7,   1,   2 ]
# Index:    0    1    2    3    4
#
# Tree:
#            (idx 0)
#               9
#             /   \
#       (idx 1)   (idx 2)
#          4         7          <-- idx 2 has no children (2*2+1 = 5, out of bounds)
#        /   \
#  (idx 3)   (idx 4)
#     1         2               <-- idx 3 & 4 are leaves (skip!)
#
# ------------------------------------------------------------------------
# STAGE 1: Fix idx 1 (Value 4)
# ------------------------------------------------------------------------
# Logic:
#   • Look at idx 1 (val 4).
#   • Left child  = 2(1)+1 = idx 3 (val 1)
#   • Right child = 2(1)+2 = idx 4 (val 2)
#   • Smaller child is 1 (at idx 3). Since 4 > 1, swap idx 1 and idx 3.
#
# Array:  [ 9,  1,  7,  4,  2 ]
# Index:    0    1    2    3    4
#
# Tree:
#            (idx 0)
#               9
#             /   \
#       (idx 1)   (idx 2)
#         [1]        7          <-- Subtree at idx 1 is now valid (1 <= 4, 2)
#        /   \
#  (idx 3)   (idx 4)
#    [4]        2               <-- 4 is now at a leaf; stop sinking.
#
# ------------------------------------------------------------------------
# STAGE 2: Fix idx 0 (Value 9) — Step A (First Swap)
# ------------------------------------------------------------------------
# Logic:
#   • Move backward to idx 0 (val 9).
#   • Left child  = 2(0)+1 = idx 1 (val 1)
#   • Right child = 2(0)+2 = idx 2 (val 7)
#   • Smaller child is 1 (at idx 1). Since 9 > 1, swap idx 0 and idx 1.
#
# Array:  [ 1,  9,  7,  4,  2 ]
# Index:    0    1    2    3    4
#
# Tree:
#            (idx 0)
#              [1]              <-- 1 is now at the root!
#             /   \
#       (idx 1)   (idx 2)
#         [9]        7          <-- 9 landed at idx 1, which breaks the rule below...
#        /   \
#  (idx 3)   (idx 4)
#     4         2
#
# ------------------------------------------------------------------------
# STAGE 3: Continue Sinking Value 9 (Now at idx 1) — Step B (Second Swap)
# ------------------------------------------------------------------------
# Logic:
#   • Value 9 is now at idx 1. Re-check its new children!
#   • Left child  = 2(1)+1 = idx 3 (val 4)
#   • Right child = 2(1)+2 = idx 4 (val 2)
#   • Smaller child is 2 (at idx 4). Since 9 > 2, swap idx 1 and idx 4.
#
# Array:  [ 1,  2,  7,  4,  9 ]
# Index:    0    1    2    3    4
#
# Tree:
#            (idx 0)
#               1               <-- 1 <= 2 and 7 (Valid!)
#             /   \
#       (idx 1)   (idx 2)
#         [2]        7          <-- 2 <= 4 and 9 (Valid!)
#        /   \
#  (idx 3)   (idx 4)
#     4        [9]              <-- 9 is at a leaf (2*4+1 = 9, out of bounds). Done!

import heapq



# **
#               1                          1      => only idx 0 is sorted not subtree. with each removal of root, the next root is only sorted.
#             /   \                      /   \     => heap enforce parent smaller then children
#            4     7   =>               2     7   => default is minheap : smallest element at root.
#          /   \                      /   \       => [1 2 7 4 9] only idx 0 is sorted not subtree
#         1     2                    4     9

def heapify_demo(arr):
    heapq.heapify(arr)
    return arr
import heapq
def minheap():
    nums = [9, 4, 7, 1, 2]

    # 1. Create Min-Heap in place (O(n))
    heapq.heapify(nums)
    print("Min-Heap array:", nums)     # -> [1, 2, 7, 4, 9]

    # 2. Peek at smallest (O(1))
    print("Smallest:", nums[0])        # -> 1

    # 3. Pop smallest (O(log n))
    smallest = heapq.heappop(nums)
    print("Popped:", smallest)         # -> 1
    print("After pop:", nums)          # -> [2, 4, 7, 9]

    # 4. Push new item (O(log n))
    heapq.heappush(nums, 0)
    print("After push 0:", nums)       # -> [0, 2, 7, 9, 4]

def maxheap():
    nums = [9, 4, 7, 1, 2]

    # 1. Negate all elements and heapify (O(n))
    max_heap = [-x for x in nums]
    heapq.heapify(max_heap)
    print("Internal array:", max_heap)     # -> [-9, -4, -7, -1, -2]

    # 2. Peek at largest (O(1)) -> negate back
    print("Largest:", -max_heap[0])        # -> 9

    # 3. Pop largest (O(log n)) -> negate back
    largest = -heapq.heappop(max_heap)
    print("Popped:", largest)              # -> 9

    # 4. Push new item (O(log n)) -> negate on push
    heapq.heappush(max_heap, -12)
    print("New largest:", -max_heap[0])    # -> 12

test_cases = [
    {"input": ([9, 4, 7, 1, 2],), "expected": [1, 2, 7, 4, 9]},
    {"input": ([3, 1, 2],),        "expected": [1, 3, 2]},
    {"input": ([1],),              "expected": [1]},
]

# ASCII STAGING (Size-2 Min-Heap):
# --------------------------------
# Init [3, 2]  -->  heapify  -->  [2, 3]      # top = 2 (weakest VIP)
# See 1        -->  1 > 2? No -->  [2, 3]      # 1 ignored
# See 5        -->  5 > 2? Yes-->  [3, 5]      # 2 kicked out, 5 enters (top = 3)
# See 6        -->  6 > 3? Yes-->  [5, 6]      # 3 kicked out, 6 enters (top = 5)
# See 4        -->  4 > 5? No -->  [5, 6]      # 4 ignored
#                                   ^
#                             Return heap[0] = 5

if __name__ == "__main__":
    for tc in test_cases:
        result = heapify_demo(*tc["input"])
        status = "PASS" if result == tc["expected"] else "FAIL"
        print(f"{status}  got={result}  expected={tc['expected']}")
