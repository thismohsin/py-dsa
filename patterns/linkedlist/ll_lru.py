# ============================================================
# LC #146 — LRU CACHE (HASH MAP + DOUBLY LINKED LIST)
# ============================================================
# INPUT:
#   cache = LRUCache(2)
#   cache.put(1, 10)   # cache: {1=10}
#   cache.put(2, 20)   # cache: {2=20, 1=10}
#   cache.get(1)       # returns 10 -> moves key 1 to front: {1=10, 2=20}
#   cache.put(3, 30)   # evicts LRU key 2 -> cache: {3=30, 1=10}
#   cache.get(2)       # returns -1 (not found)
#
# INTUITION:
#   - A hash map (`self.cache`) maps `key -> Node` so we can find any
#     node in O(1) time without walking the list.
#   - A doubly linked list orders nodes from Most Recently Used (`self.head`)
#     to Least Recently Used (`self.tail`).
#   - Because each node has BOTH `prev` and `next` pointers, we can unlink
#     any node from the middle and move it to `self.head` in O(1) time.
#
# VISUAL:
#   Hash Map: { 1: Node(1,10), 3: Node(3,30) }
#                    |              |
#                    v              v
#   List:   head -> [3:30] <====> [1:10] <- tail
#                  (Most Recent)   (Least Recent -> evicted first)


class DNode:
    def __init__(self, key: int, val: int) -> None:
        self.key = key
        self.val = val
        self.prev: "DNode | None" = None
        self.next: "DNode | None" = None


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.cache: dict[int, DNode] = {}
        self.head: DNode | None = None  # Most Recently Used (MRU)
        self.tail: DNode | None = None  # Least Recently Used (LRU)

    # Helper 1: Detach an existing node from anywhere in the list
    def _remove(self, node: DNode) -> None:
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next  # `node` was the head

        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev  # `node` was the tail

        node.prev = None
        node.next = None

    # Helper 2: Insert a node at the front (`self.head`) as Most Recently Used
    def _add_to_front(self, node: DNode) -> None:
        node.prev = None
        node.next = self.head

        if self.head is not None:
            self.head.prev = node
        self.head = node

        if self.tail is None:
            self.tail = node  # First node in an empty list

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self._remove(node)
        self._add_to_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.capacity <= 0:
            return

        # Case 1: Key already exists -> update value and move to front
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self._remove(node)
            self._add_to_front(node)
            return

        # Case 2: Cache is full -> evict the Least Recently Used (`self.tail`)
        if len(self.cache) == self.capacity and self.tail is not None:
            lru_node = self.tail
            self._remove(lru_node)
            del self.cache[lru_node.key]

        # Insert the new node at the front
        new_node = DNode(key, value)
        self.cache[key] = new_node
        self._add_to_front(new_node)


# ============================================================
# QUICK TEST RUN
# ============================================================
if __name__ == "__main__":
    lru = LRUCache(2)
    lru.put(1, 10)
    lru.put(2, 20)
    print(lru.get(1))    # 10 (key 1 becomes MRU; key 2 is now LRU)
    lru.put(3, 30)       # Evicts key 2
    print(lru.get(2))    # -1 (evicted)
    print(lru.get(3))    # 30
    lru.put(4, 40)       # Evicts key 1
    print(lru.get(1))    # -1 (evicted)
    print(lru.get(3))    # 30
    print(lru.get(4))    # 40
