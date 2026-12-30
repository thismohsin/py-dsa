class Node:
    def __init__(self, data: int, next: "Node | None" = None) -> None:
        self.data = data
        self.next = next


# ============================================================
# 1. LC #24 — SWAP NODES IN PAIRS
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> [4] -> [5] -> None
# OUTPUT: [2] -> [1] -> [4] -> [3] -> [5] -> None
#
# INTUITION: Handle the first pair (`[1]` and `[2]`) to get the new `head` (`[2]`).
#            Keep `prev` at the tail of the already-swapped section (`[1]`),
#            swap the next two nodes (`first` and `second`), and move `prev` forward.
#
# VISUAL:
#   prev    first   second   rest
#   [1] ---> [3] ---> [4] ---> [5]
#    |        ^        |
#    +--------|--------+
#             +--------+

#
# ================================================================================
#  ZOOM-IN: ITERATION 1  (Swapping [1] and)
# ================================================================================
#
#  INITIAL STATE (Before loop body runs)
#
#    [dummy] ────> [1] ────> [2] ────> [3] ────> None
#      ▲            ▲         ▲
#     prev        first     second
#
#         │
#         ▼  LINE 1:  first.next = second.next
#                     ([1] skips [2] and grabs [3] so we don't lose)
#
#                   ┌───────────────────┐
#                   │                   ▼
#    [dummy] ────> [1]       [2] ────> [3] ────> None
#      ▲            ▲         ▲
#     prev        first     second
#
#         │
#         ▼  LINE 2:  second.next = first
#                     ([2] turns around and points backward to)
#
#                   ┌───────────────────┐
#                   │                   ▼
#    [dummy] ────> [1] <──── [2]       [3] ────> None
#      ▲            ▲         ▲
#     prev        first     second
#
#         │
#         ▼  LINE 3:  prev.next = second
#                     ([dummy] lets go of [1] and points to)
#
#         ┌───────────────────┐
#         │         ┌─────────┼─────────┐
#         │         │         ▼         ▼
#    [dummy]       [1] <──── [2]       [3] ────> None
#      ▲            ▲         ▲
#     prev        first     second
#
#    (Untangle the visual — same arrows, straightened out):
#
#    [dummy] ────> [2] ────> [1] ────> [3] ────> None
#      ▲                      ▲
#     prev                  first
#
#         │
#         ▼  LINE 4:  prev = first
#                     (Slide `prev` forward to, right before the next pair)
#
#    [dummy] ────> [2] ────> [1] ────> [3] ────> None
#                             ▲
#                            prev   (Ready for next pair!)
# ================================================================================

def swap_pairs(head: Node | None) -> Node | None:
    dummy = Node(0, head)
    prev = dummy

    while prev.next and prev.next.next:
        first = prev.next
        second = first.next

        # Re-wire the 3 links
        first.next = second.next
        second.next = first
        prev.next = second

        # Move the single anchor forward
        prev = first

    return dummy.next




# ============================================================
# 2. LC #61 — ROTATE LIST RIGHT BY K PLACES
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> [4] -> [5] -> None, k = 2
# OUTPUT: [4] -> [5] -> [1] -> [2] -> [3] -> None
#
# INTUITION: 1) Find the length and the current `tail`.
#            2) Connect `tail.next = head` to turn the list into a circle.
#            3) Walk `length - (k % length) - 1` steps from `head` to reach
#               the `new_tail`, save `new_head = new_tail.next`, and cut the circle.
#
# VISUAL (length = 5, k = 2 -> cut after 5 - 2 - 1 = 2 steps):
#   [1] -> [2] -> [3] --X--> [4] -> [5]
#    ^             |          |      |
#    |          new_tail   new_head  |
#    +-------------------------------+

def rotate_right(head: Node | None, k: int) -> Node | None:
    if head is None or head.next is None or k == 0:
        return head

    # 1. Measure length and locate tail
    length = 1
    tail = head
    while tail.next is not None:
        tail = tail.next
        length += 1

    # 2. Reduce k modulo length
    k = k % length
    if k == 0:
        return head

    # 3. Form a ring and walk to the new tail
    tail.next = head
    steps = length - k - 1
    new_tail = head
    for _ in range(steps):
        new_tail = new_tail.next

    # 4. Break the ring and return the new head
    new_head = new_tail.next
    new_tail.next = None
    return new_head


# ============================================================
# 3. LC #92 — REVERSE LINKED LIST II (BETWEEN LEFT AND RIGHT)
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> [4] -> [5] -> None, left = 2, right = 4
# OUTPUT: [1] -> [4] -> [3] -> [2] -> [5] -> None
#
# INTUITION: 1) Walk to `left_node` (index `left`) and remember `before_left`.
#            2) Walk to `right_node` (index `right`) and remember `after_right`.
#            3) Disconnect the sublist, reverse it cleanly with standard 3-pointer
#               reversal, and stitch `before_left -> new_sub_head` and `left_node -> after_right`.
#
# VISUAL:
#   before_left    [reversed sublist]    after_right
#      [1] ------> [4] -> [3] -> [2] ------> [5] -> None

def reverse_between(head: Node | None, left: int, right: int) -> Node | None:
    if head is None or left == right:
        return head

    # 1. Locate `before_left` and `left_node`
    before_left = None
    left_node = head
    for _ in range(left - 1):
        before_left = left_node
        left_node = left_node.next

    # 2. Locate `right_node` and `after_right`
    right_node = left_node
    for _ in range(right - left):
        right_node = right_node.next
    after_right = right_node.next

    # 3. Isolate the sublist and reverse it normally
    right_node.next = None
    prev = None
    curr = left_node
    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    # Now `prev` is the new front of the sublist, and `left_node` is its tail
    if before_left is not None:
        before_left.next = prev
    else:
        head = prev

    left_node.next = after_right
    return head


# ============================================================
# 4. LC #148 — SORT LIST (MERGE SORT)
# ============================================================
# INPUT:  head -> [4] -> [2] -> [1] -> [3] -> None
# OUTPUT: [1] -> [2] -> [3] -> [4] -> None
#
# INTUITION: Split the list in half using `slow` and `fast` pointers,
#            cut the link in the middle (`slow.next = None`), recursively
#            sort both halves, and merge the two sorted halves together.
#
# VISUAL:
#         [4] -> [2] -> [1] -> [3]
#                 /            \
#          [4] -> [2]        [1] -> [3]     (split)
#            /    \            /    \
#          [4]    [2]        [1]    [3]     (base case: 1 node)
#            \    /            \    /
#          [2] -> [4]        [1] -> [3]     (merge)
#                 \            /
#         [1] -> [2] -> [3] -> [4]          (final merge)

def _merge_sorted(left_head: Node | None, right_head: Node | None) -> Node | None:
    dummy = Node(0)
    curr = dummy                 # Points to the tail of our growing merged list

    left_curr = left_head        # Moving node pointer in left chain
    right_curr = right_head      # Moving node pointer in right chain

    # Compare the front node of both chains and attach the smaller one
    while left_curr and right_curr:
        if left_curr.data <= right_curr.data:
            curr.next = left_curr
            left_curr = left_curr.next
        else:
            curr.next = right_curr
            right_curr = right_curr.next

        curr = curr.next         # Advance merged tail forward

    # Attach whichever chain still has leftover nodes
    curr.next = left_curr or right_curr

    return dummy.next


def sort_list(head: Node | None) -> Node | None:
    # Base case: 0 or 1 node is already sorted
    if not head or not head.next:
        return head

    # 1. Split the list into two halves using slow & fast pointers
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    right_head = slow.next
    slow.next = None             # Cut the link between left half and right half

    # 2. Recursively sort both halves, then zip them together
    left_sorted = sort_list(head)
    right_sorted = sort_list(right_head)

    return _merge_sorted(left_sorted, right_sorted)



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
    # 1. Swap Nodes in Pairs
    h1 = Node(1, Node(2, Node(3, Node(4, Node(5)))))
    print_ll(swap_pairs(h1))                    # 2 -> 1 -> 4 -> 3 -> 5 -> None

    # 2. Rotate Right by 2
    h2 = Node(1, Node(2, Node(3, Node(4, Node(5)))))
    print_ll(rotate_right(h2, 2))               # 4 -> 5 -> 1 -> 2 -> 3 -> None

    # 3. Reverse Between (positions 2 to 4)
    h3 = Node(1, Node(2, Node(3, Node(4, Node(5)))))
    print_ll(reverse_between(h3, 2, 4))         # 1 -> 4 -> 3 -> 2 -> 5 -> None

    # 4. Sort List
    h4 = Node(4, Node(2, Node(1, Node(3))))
    print_ll(sort_list(h4))                     # 1 -> 2 -> 3 -> 4 -> None
