import heapq


class Node:
    def __init__(self, data: int, next: "Node | None" = None) -> None:
        self.data = data
        self.next = next


# ============================================================
# 1. LC #25 — REVERSE NODES IN k-GROUP
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> [4] -> [5] -> None, k = 2
# OUTPUT: [2] -> [1] -> [4] -> [3] -> [5] -> None
#
# INTUITION: 1) Look ahead `k - 1` steps from `curr` to find `kth`.
#               If we hit `None`, fewer than `k` nodes remain—attach
#               the leftover tail as-is and stop.
#            2) Reverse the `k` nodes from `curr` to `kth` normally.
#            3) Connect the previous group's tail (`prev_group_tail`)
#               to `kth` (the new front of this group), and remember
#               `curr` as the new `prev_group_tail`.
#
# VISUAL (k = 2):
#   Group 1 reversed:   [2] -> [1]
#                               |  (prev_group_tail)
#                               v
#   Group 2 reversed:          [4] -> [3]
#                                      |  (prev_group_tail)
#                                      v
#   Leftover (< k):                   [5] -> None

def reverse_k_group(head: Node | None, k: int) -> Node | None:
    if head is None or k <= 1:
        return head

    new_head = None
    prev_group_tail = None
    curr = head

    while curr is not None:
        # 1. Check if at least k nodes exist starting at `curr`
        kth = curr
        for _ in range(k - 1):
            kth = kth.next
            if kth is None:
                # Fewer than k nodes left: attach remaining nodes as-is and finish
                if prev_group_tail is not None:
                    prev_group_tail.next = curr
                return new_head if new_head is not None else head

        next_group_start = kth.next

        # 2. Reverse these k nodes normally (from `curr` up to `kth`)
        prev = None
        node = curr
        while node is not next_group_start:
            nxt = node.next
            node.next = prev
            prev = node
            node = nxt

        # Now `kth` is the front of the reversed group, and `curr` is its tail
        if new_head is None:
            new_head = kth
        if prev_group_tail is not None:
            prev_group_tail.next = kth

        prev_group_tail = curr
        curr = next_group_start

    return new_head if new_head is not None else head


# ============================================================
# 2. LC #23 — MERGE k SORTED LISTS
# ============================================================
# INPUT:  lists = [
#           [1] -> [4] -> [5] -> None,
#           [1] -> [3] -> [4] -> None,
#           [2] -> [6] -> None
#         ]
# OUTPUT: [1] -> [1] -> [2] -> [3] -> [4] -> [4] -> [5] -> [6] -> None
#
# INTUITION: Put the head node of each non-empty list into a min-heap
#            so the smallest available node is always on top.
#            Repeatedly pop the smallest node, attach it to `tail`,
#            and push its `.next` node (if any) into the heap.
#
# VISUAL:
#   Min-Heap holds current front of each list:
#     [ (1, list0), (1, list1), (2, list2) ]
#          |
#          v  pop smallest & push its .next (4)
#   Result: [1] -> ...

#
# INPUT LISTS (Already sorted)        MIN-HEAP (Tracks front of each list)
# List 0: [1] -> 4 -> 5                   ┌───────────┐
# List 1: [1] -> 3 -> 4       ──────►     │  (1, L0)  │  <-- Smallest at top
# List 2: [2] -> 6                        │  (1, L1)  │
#                                         │  (2, L2)  │
#                                         └─────┬─────┘
#                                               │ 1. Pop minimum: (1, L0)
#                                               ▼
# RESULT: dummy -> 1 (from L0)
#                  ▲
#                  └── 2. Push L0's next node (4) into the heap!
#
# -------------------------------------------------------------------------
# NEXT STATE:
# List 0:  1  -> [4] -> 5                 ┌───────────┐
# List 1: [1] -> 3 -> 4       ──────►     │  (1, L1)  │  <-- New smallest!
# List 2: [2] -> 6                        │  (2, L2)  │
#                                         │  (4, L0)  │
#                                         └─────┬─────┘
#                                               │ Pop (1, L1), push (3, L1)
#                                               ▼
# RESULT: dummy -> 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6

import heapq
from typing import List, Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        min_heap = []

        # 1. Push the head of each non-empty list into the heap
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(min_heap, (node.val, i, node))

        dummy = curr = ListNode(0)

        # 2. Pop the smallest node, attach it, and push its next node
        while min_heap:
            val, i, node = heapq.heappop(min_heap)
            curr.next = node
            curr = curr.next

            if node.next:
                heapq.heappush(min_heap, (node.next.val, i, node.next))

        return dummy.next



# ============================================================
# QUICK TEST RUN
# ============================================================
def print_ll(head: Node | None) -> None:
    parts = []
    while head is not None:
        parts.append(str(head.data))
        head = head.next
    print(" -> ".join(parts) + " -> None")


if __name__ == "__main__":
    # 1. Reverse Nodes in k-Group (k = 2 and k = 3)
    h1 = Node(1, Node(2, Node(3, Node(4, Node(5)))))
    print_ll(reverse_k_group(h1, 2))               # 2 -> 1 -> 4 -> 3 -> 5 -> None

    h2 = Node(1, Node(2, Node(3, Node(4, Node(5)))))
    print_ll(reverse_k_group(h2, 3))               # 3 -> 2 -> 1 -> 4 -> 5 -> None

    # 2. Merge k Sorted Lists
    l1 = Node(1, Node(4, Node(5)))
    l2 = Node(1, Node(3, Node(4)))
    l3 = Node(2, Node(6))
    print_ll(merge_k_lists([l1, l2, l3]))          # 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6 -> None
