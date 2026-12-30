class Node:
    def __init__(self, data: int, next: "Node | None" = None) -> None:
        self.data = data
        self.next = next


# ============================================================
# 1. LC #206 — REVERSE LINKED LIST
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> None
# OUTPUT: [3] -> [2] -> [1] -> None
#
# INTUITION: Walk through the list with three pointers (`prev`, `curr`, `nxt`).
#            Save `curr.next` before flipping `curr.next` backward to `prev`,
#            then slide `prev` and `curr` one step forward.
#
# VISUAL:
#   prev    curr    nxt
#   None <-- [1]    [2] -> [3] -> None

def reverse_ll(head: Node | None) -> Node | None:
    prev = None
    curr = head
    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


# ============================================================
# 2. LC #141 — LINKED LIST CYCLE
# ============================================================
# INPUT:  [1] -> [2] -> [3] --+
#                 ^           |
#                 +-----------+
# OUTPUT: True (returns False if the list ends at None)
#
# INTUITION: Move `slow` 1 step and `fast` 2 steps at a time.
#            If there is a loop, `fast` laps `slow` and they meet
#            on the exact same node (`slow is fast`).
#
# VISUAL:
#   slow (1 step)  -->  [2] -> [3]
#   fast (2 steps) -->   ^      |
#                        +------+

def has_cycle(head: Node | None) -> bool:
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


# ============================================================
# 3. LC #160 — INTERSECTION OF TWO LINKED LISTS
# ============================================================
# INPUT:  headA: [4] -> [1] \
#                            -> [8] -> [4] -> [5] -> None
#         headB: [5] -> [6] /
# OUTPUT: Node([8]) (returns None if they never share a node)
#
# INTUITION: Advance `pA` and `pB` one step at a time. When a pointer
#            reaches `None`, switch it to the OTHER list's head.
#            Both pointers walk the exact same total distance (lenA + lenB)
#            and meet at the shared node (or both hit None together).

def get_intersection_node(headA: Node | None, headB: Node | None) -> Node | None:
    if headA is None or headB is None:
        return None

    pA = headA
    pB = headB
    while pA is not pB:
        pA = pA.next if pA is not None else headB
        pB = pB.next if pB is not None else headA
    return pA


# ============================================================
# 4. LC #19 — REMOVE NTH NODE FROM END OF LIST
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> [4] -> [5] -> None, n = 2
# OUTPUT: head -> [1] -> [2] -> [3] -> [5] -> None
#
# INTUITION: Move `fast` `n` steps ahead first. If `fast` is `None`,
#            we are removing `head` itself (`return head.next`).
#            Otherwise, move `slow` and `fast` together until `fast` hits
#            the last node—`slow` now sits right before the target node.
#
# VISUAL (n = 2):
#                 slow          fast
#   [1] -> [2] -> [3] -> [4] -> [5] -> None
#                  \             ^
#                   +--- skip ---+

def remove_nth_from_end(head: Node | None, n: int) -> Node | None:
    if head is None:
        return None

    fast = head
    for _ in range(n):
        fast = fast.next

    # If fast walked off the end, n equals the list length -> delete head
    if fast is None:
        return head.next

    slow = head
    while fast.next is not None:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next
    return head


# ============================================================
# 5. LC #234 — PALINDROME LINKED LIST
# ============================================================
# INPUT:  head -> [1] -> [2] -> [2] -> [1] -> None
# OUTPUT: True (returns False if values don't mirror)
#
# INTUITION: 1) Find the middle using `slow` (1 step) and `fast` (2 steps).
#            2) Reverse the second half starting after `slow`.
#            3) Compare the first half and reversed second half node by node.
#
# VISUAL:
#   First half:           [1] -> [2]
#   Reversed second half: [1] -> [2]  (match!)

def is_palindrome(head: Node | None) -> bool:
    if head is None or head.next is None:
        return True

    # Step 1: Find end of first half
    slow = head
    fast = head
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next

    # Step 2: Reverse second half
    prev = None
    curr = slow.next
    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    # Step 3: Compare both halves
    first = head
    second = prev
    while second is not None:
        if first.data != second.data:
            return False
        first = first.next
        second = second.next

    return True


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
    # 1. Reverse
    h = Node(1, Node(2, Node(3, Node(4, Node(5)))))
    print_ll(reverse_ll(h))                                # 5 -> 4 -> 3 -> 2 -> 1 -> None

    # 2. Cycle
    n1, n2, n3 = Node(1), Node(2), Node(3)
    n1.next, n2.next, n3.next = n2, n3, n2
    print(has_cycle(n1))                                   # True
    print(has_cycle(Node(1, Node(2))))                     # False

    # 3. Intersection
    shared = Node(8, Node(4, Node(5)))
    listA = Node(4, Node(1, shared))
    listB = Node(5, Node(6, Node(1, shared)))
    hit = get_intersection_node(listA, listB)
    print(hit.data if hit else None)                       # 8

    # 4. Remove Nth From End
    h2 = Node(1, Node(2, Node(3, Node(4, Node(5)))))
    print_ll(remove_nth_from_end(h2, 2))                   # 1 -> 2 -> 3 -> 5 -> None

    # 5. Palindrome
    pal = Node(1, Node(2, Node(2, Node(1))))
    print(is_palindrome(pal))                              # True
    print(is_palindrome(Node(1, Node(2, Node(3)))))        # False
