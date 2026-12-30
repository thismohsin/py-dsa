# times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]   # [from_node, to_node, travel_time]
# n = 4                                       # 4 nodes labeled 1, 2, 3, 4
# k = 2                                       # Signal starts at node 2


# Visual Graph (Directed + Weighted):
#           (1)
#          /   \
#    10s  /     \  1s   BFS-queue: 1  ->    2   -3
#        v       v                 0s ->    10s  = 10s to reach 2
#       (2) <--- (3)    MINHEAP:  1  -> 3 -> 2
#            2s                   0s +  1s + 2s = 3s to reach 2

# Step 0: Start at node 1 (time = 0)
#   Min-Heap: [ (0s, node 1) ]
#   Visited:  { }
#
# Step 1: Pop smallest -> (0s, node 1). Lock in 1! Push neighbors (10s, 2) and (1s, 3)
#   Min-Heap: [ (1s, node 3), (10s, node 2) ]    <-- Heap automatically puts 1s in front!
#   Visited:  { 1 }
#
# Step 2: Pop smallest -> (1s, node 3). Lock in 3! Push neighbor (1s + 2s = 3s, node 2)
#   Min-Heap: [ (3s, node 2), (10s, node 2) ]    <-- 3s moves ahead of 10s!
#   Visited:  { 1, 3 }
#
# Step 3: Pop smallest -> (3s, node 2). Lock in 2!
#   Min-Heap: [ (10s, node 2) ]
#   Visited:  { 1, 3, 2 }   <-- All n=3 nodes visited! Max time locked in = 3s!
#
# Step 4: Pop (10s, node 2) -> Already in visited -> Skip!
#   Result -> Return 3!


import heapq
# times = [[2, 1, 2], [2, 4, 10], [1, 3, 1], [3, 4, 3]]
# n = 4
# k = 2
# # Output: 6
#            2s               1s
#    (2) ----------> (1) ----------> (3)
#
#     |                               |
#     | 10s (slow)                    | 3s
#     v                               v
#    (4) <────────────────────────────┘
# adjacency_list*
# graph = [
#     [],               # 0 (unused)
#     [(3, 1)],         # 1 -> 3 (1s)
#     [(1, 2), (4, 10)],# 2 -> 1 (2s), 4 (10s)
#     [(4, 3)],         # 3 -> 4 (3s)
#     []                # 4 -> none
# ]



class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        # 1. Build a 0-indexed filing cabinet (indices 0 to n - 1 are nodes)
        #    Each drawer stores pairs of (neighbor_node, travel_time)
        graph = [[] for _ in range(n)]
        for from_node, to_node, travel_time in times:
            graph[from_node].append((to_node, travel_time))

        # 2. Set up Dijkstra's trackers:
        #    - visited:  nodes whose FASTEST arrival time is permanently locked in
        #    - min_heap: priority waiting room storing (arrival_time, node)
        #                heapq ALWAYS sorts by the 1st item in the tuple (arrival_time)
        visited = set()
        min_heap = [(0, k)]   # Start at node k at time = 0 seconds
        max_time = 0          # Tracks when the LAST node receives the signal

        # 3. Process signals in order from FASTEST arrival time to SLOWEST
        while min_heap:
            # Pull out the entry with the smallest arrival_time
            curr_time, curr_node = heapq.heappop(min_heap)

            # If this node was already locked in by an earlier, faster route, ignore this slow copy
            if curr_node in visited:
                continue

            # Otherwise, this IS the fastest possible way to reach curr_node! Lock it in.
            visited.add(curr_node)
            max_time = max(max_time, curr_time)

            # Send the signal forward to all unvisited neighbors
            for neighbor, travel_time in graph[curr_node]:
                if neighbor not in visited:
                    new_time = curr_time + travel_time
                    heapq.heappush(min_heap, (new_time, neighbor))

        # 4. If we locked in all n nodes, return max_time; otherwise some node was unreachable (-1)
        if len(visited) == n:
            return max_time
        return -1
