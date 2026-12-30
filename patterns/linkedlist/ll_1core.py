# ============================================================
# 1. NODE DEFINITION
# ============================================================
# INTUITION: A box holding a value (`data`) and a pointer (`next`)
#            to the next box in the chain.
#
# VISUAL:
#   +------+------+
#   | data | next |---> None
#   +------+------+

class Node:
    def __init__(self, data: int, next: "Node | None" = None) -> None:
        self.data = data
        self.next = next


# ============================================================
# 2. CREATE LINKED LIST
# ============================================================
# INPUT:  None
# OUTPUT: head -> [1] -> [2] -> [3] -> [4] -> [5] -> None
#
# INTUITION: Build nodes from back to front so each node already
#            has a target to point its `next` reference to.

def create_ll() -> Node:
    node5 = Node(5)
    node4 = Node(4, node5)
    node3 = Node(3, node4)
    node2 = Node(2, node3)
    node1 = Node(1, node2)
    return node1


# ============================================================
# 3. PRINT LINKED LIST
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> None
# OUTPUT: Prints "1 -> 2 -> 3 -> None"
#
# INTUITION: Start a walker (`curr`) at `head` and step forward
#            via `curr = curr.next` until falling off at `None`.
#
# VISUAL:
#   curr
#    v
#   [1] -> [2] -> [3] -> None

def print_ll(head: Node | None) -> None:
    curr = head
    parts = []
    while curr is not None:
        parts.append(str(curr.data))
        curr = curr.next
    print(" -> ".join(parts) + " -> None")


# ============================================================
# 4. SEARCH LINKED LIST
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> None, target = 2
# OUTPUT: True (returns False if target is not found)
#
# INTUITION: Walk node by node. Return True the moment `curr.data`
#            matches `target`. If the loop reaches `None`, return False.

def search_ll(head: Node | None, target: int) -> bool:
    curr = head
    while curr is not None:
        if curr.data == target:
            return True
        curr = curr.next
    return False


# ============================================================
# 5. ADD AT HEAD (PREPEND)
# ============================================================
# INPUT:  head -> [1] -> [2] -> None, data = 0
# OUTPUT: [0] -> [1] -> [2] -> None
#
# INTUITION: Create a new node, point its `next` to the old `head`,
#            and return the new node as the new `head`.
#
# VISUAL:
#   new_node       old head
#     [0] ---------> [1] -> [2] -> None

def add_head(head: Node | None, data: int) -> Node:
    new_node = Node(data)
    new_node.next = head
    return new_node


# ============================================================
# 6. ADD AT TAIL (APPEND)
# ============================================================
# INPUT:  head -> [1] -> [2] -> None, data = 3
# OUTPUT: head -> [1] -> [2] -> [3] -> None
#
# INTUITION: Walk until `curr` stops ON the last node (`curr.next is None`),
#            then attach `new_node` to `curr.next`.
#
# VISUAL:
#                  curr       new_node
#   [1] ---------> [2] ------> [3] -> None

def add_tail(head: Node | None, data: int) -> Node:
    new_node = Node(data)
    if head is None:
        return new_node

    curr = head
    while curr.next is not None:
        curr = curr.next
    curr.next = new_node
    return head


# ============================================================
# 7. INSERT AFTER A VALUE
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> None, data = 99, value = 2
# OUTPUT: head -> [1] -> [2] -> [99] -> [3] -> None
#
# INTUITION: Find `curr` where `curr.data == value`. Point `new_node.next`
#            to `curr.next` FIRST so you don't lose the rest of the list,
#            then point `curr.next` to `new_node`.
#
# VISUAL:
#          curr
#   [1] -> [2] --X--> [3] -> None
#            \       ^
#             v     /
#             [99] -

def insert(head: Node | None, data: int, value: int) -> Node | None:
    curr = head
    while curr is not None:
        if curr.data == value:
            new_node = Node(data)
            new_node.next = curr.next
            curr.next = new_node
            return head
        curr = curr.next
    return head


# ============================================================
# 8. DELETE BY VALUE
# ============================================================
# INPUT:  head -> [1] -> [2] -> [3] -> None, target = 2
# OUTPUT: head -> [1] -> [3] -> None
#
# INTUITION: If `head` is the target, simply return `head.next`.
#            Otherwise, stop one step BEFORE the target (`curr.next.data == target`)
#            and bypass it using `curr.next = curr.next.next`.
#
# VISUAL:
#   curr
#   [1] --X--> [2] ---> [3] -> None
#    \                  ^
#     \________________/

def delete_value(head: Node | None, target: int) -> Node | None:
    if head is None:
        return None
    if head.data == target:
        return head.next

    curr = head
    while curr.next is not None:
        if curr.next.data == target:
            curr.next = curr.next.next
            return head
        curr = curr.next
    return head


# ============================================================
# QUICK TEST RUN
# ============================================================
if __name__ == "__main__":
    head = create_ll()
    print_ll(head)                  # 1 -> 2 -> 3 -> 4 -> 5 -> None

    print(search_ll(head, 3))       # True
    print(search_ll(head, 99))      # False

    head = add_head(head, 0)
    print_ll(head)                  # 0 -> 1 -> 2 -> 3 -> 4 -> 5 -> None

    head = add_tail(head, 6)
    print_ll(head)                  # 0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> None

    head = insert(head, 99, 3)
    print_ll(head)                  # 0 -> 1 -> 2 -> 3 -> 99 -> 4 -> 5 -> 6 -> None

    head = delete_value(head, 99)
    print_ll(head)                  # 0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> None

    head = delete_value(head, 0)
    print_ll(head)                  # 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> None
