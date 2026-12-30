class Node:
    def __init__(self, data: int, next: "Node | None" = None) -> None:
        self.data = data
        self.next = next


# ============================================================
# 1. LC #21 — MERGE TWO SORTED LISTS
# ============================================================
# INPUT:  list1 -> [1] -> [2] -> [4] -> None
#         list2 -> [1] -> [3] -> [4] -> None
# OUTPUT: [1] -> [1] -> [2] -> [3] -> [4] -> [4] -> None
#
# INTUITION: Pick the smaller starting node to be `head` and `tail`.
#            Then repeatedly compare `list1.data` and `list2.data`,
#            attaching the smaller node to `tail.next` and advancing it.
#            When one list runs out, attach the rest of the other list.
#
# VISUAL:
#   list1: [1] -> [2] -> [4]
#           |
#           v
#   head:  [1] -> [1] -> [2] -> ...
#                  ^
#   list2:        [1] -> [3] -> [4]

def merge_two_lists(head1: Node | None, head2: Node | None) -> Node | None:
    dummy = Node(0, None)
    head3 = dummy

    curr1 = head1
    curr2 = head2
    curr3 = head3

    while curr1 is not None and curr2 is not None:
        if curr1.data <= curr2.data:
            curr3.next = curr1
            curr1 = curr1.next
        else:
            curr3.next = curr2
            curr2 = curr2.next

        curr3 = curr3.next

    if curr1 is not None:
        curr3.next = curr1
    else:
        curr3.next = curr2

    return dummy.next


# ============================================================
# 2. LC #2 — ADD TWO NUMBERS
# ============================================================
# INPUT:  l1 -> [2] -> [4] -> [3] -> None   (represents 342)
#         l2 -> [5] -> [6] -> [4] -> None   (represents 465)
# OUTPUT: [7] -> [0] -> [8] -> None         (represents 807)
#
# INTUITION: Digits are stored backward (ones place first), just like
#            elementary school addition from right to left. Walk both lists
#            together, add `v1 + v2 + carry`, create a node for `total % 10`,
#            and pass `total // 10` as the next `carry`.
#
# VISUAL:
#     [2] -> [4] -> [3]
#   + [5] -> [6] -> [4]
#   -------------------
#     [7] -> [0] -> [8]   (carry 1 from 4 + 6 = 10)

def add_two_numbers(head1: Node | None, head2: Node | None) -> Node | None:
    dummy = Node(0, None)
    head = dummy
    carry = 0

    curr1 = head1
    curr2 = head2
    curr3 = head3

    while curr1 is not None or curr2 is not None or carry > 0:
        # 1. Get digits (use 0 if one chain has already ended)
        if curr1 is not None:
            val1 = curr1.data
        else:
            val1 = 0

        if curr2 is not None:
            val2 = curr2.data
        else:
            val2 = 0

        # 2. Add digits + carry
        total = val1 + val2 + carry
        carry = total // 10
        digit = total % 10

        # 3. Always attach to tail (no `if head is None` check needed!)
        curr3.next = Node(digit, None)
        curr3 = curr3.next

        # 4. Advance pointers if they haven't hit None
        if curr1 is not None:
            curr1 = curr1.next
        if curr2 is not None:
            curr2 = curr2.next

    return dummy.next



# ============================================================
# 3. LC #1669 — MERGE IN BETWEEN LINKED LISTS
# ============================================================
# INPUT:  list1 -> [10] -> [1] -> [13] -> [6] -> [9] -> [5] -> None
#         a = 3, b = 4
#         list2 -> [100] -> [101] -> [102] -> None
# OUTPUT: [10] -> [1] -> [13] -> [100] -> [101] -> [102] -> [5] -> None
#
# INTUITION: Find the node right BEFORE index `a` (`prev_a`) and the node
#            right AFTER index `b` (`after_b`). Connect `prev_a.next` to
#            `list2`, walk to the end of `list2`, and connect its tail to `after_b`.
#
# VISUAL:
#   idx:    0      1      2       3     4      5
#         [10] -> [1] -> [13] --X--> [6]->[9]--X--> [5] -> None
#                         |                          ^
#                      prev_a                     after_b
#                         \                          |
#                          +-> [100] -> [101] -> [102]

def merge_in_between(list1: Node, a: int, b: int, list2: Node) -> Node:
    # 1. Stop at index (a - 1)
    prev_a = list1
    for _ in range(a - 1):
        prev_a = prev_a.next

    # 2. Walk from (a - 1) to index b, then step one more to get after_b
    node_b = prev_a
    for _ in range(b - a + 1):
        node_b = node_b.next
    after_b = node_b.next

    # 3. Splice list2 in between prev_a and after_b
    prev_a.next = list2

    tail2 = list2
    while tail2.next is not None:
        tail2 = tail2.next
    tail2.next = after_b

    return list1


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
    # 1. Merge Two Sorted Lists
    l1 = Node(1, Node(2, Node(4)))
    l2 = Node(1, Node(3, Node(4)))
    print_ll(merge_two_lists(l1, l2))          # 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> None

    # 2. Add Two Numbers (342 + 465 = 807)
    n1 = Node(2, Node(4, Node(3)))
    n2 = Node(5, Node(6, Node(4)))
    print_ll(add_two_numbers(n1, n2))          # 7 -> 0 -> 8 -> None

    # 3. Merge In Between (replace indices 3..4 with list2)
    m1 = Node(10, Node(1, Node(13, Node(6, Node(9, Node(5))))))
    m2 = Node(100, Node(101, Node(102)))
    print_ll(merge_in_between(m1, 3, 4, m2))   # 10 -> 1 -> 13 -> 100 -> 101 -> 102 -> 5 -> None
