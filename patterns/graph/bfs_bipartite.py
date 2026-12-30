#    [RED] ----------- [BLUE]   (Valid edge)
#    [RED] ----------- [RED]    (Invalid -> Return False)
#    [BLUE] ---------- [BLUE]   (Invalid -> Return False)
#
#    [0:RED] ----- (1)                   (4) ------- (5)
#
#       |           |
#      (3) ------- (2)
#
#    [0:RED] --- [1:BLUE]                (4) ------- (5)
#
#       |           |
#    [3:BLUE] ---- (2)
#
#    [0:RED] --- [1:BLUE]                (4) ------- (5)
#
#       |           |
#    [3:BLUE] -- [2:RED]     <-- Island 1 is completely done! Every line connects RED to BLUE.

#
# graph = [[1, 3], [0, 2], [1, 3], [0, 2]]
#
#
# Index (Node)   Inner List (Neighbors)    What it means in plain English
# -------------------------------------------------------------------------
# graph[0]  -->  [1, 3]                    Node 0 is connected to 1 and 3
# graph[1]  -->  [0, 2]                    Node 1 is connected to 0 and 2
# graph[2]  -->  [1, 3]                    Node 2 is connected to 1 and 3
# graph[3]  -->  [0, 2]                    Node 3 is connected to 0 and 2
#
# Start with 4 nodes:       Connect graph[0] =:      Connect the rest:
#
#    (0)      (1)              (0) ---- (1)                   (0) ---- (1)
#
#                               |                              |        |
#    (3)      (2)              (3)      (2)                   (3) ---- (2)

from collections import deque

class Solution:
    #graph = [[1, 3], [0, 2], [1, 3], [0, 2]]
    def isBipartite(self, graph: list[list[int]]) -> bool:
        total_vertices = len(graph)

        # 1. Traversal tracker: remembers which vertices we have already processed
        visited = set()

        # 2. Team assignment sheet:
        #     0 = Unassigned
        #     1 = Team RED
        #    -1 = Team BLUE
        team = [0] * total_vertices

        # Scan every vertex (0 to n-1) so we don't miss disconnected islands
        for vertex in range(total_vertices):
            if vertex in visited:
                continue

            # Start a new island: put this first vertex on Team RED (1)
            visited.add(vertex)
            team[vertex] = 1

            queue = deque()
            queue.append(vertex)

            # Process wave by wave (layer by layer)
            while queue:
                curr_vertex = queue.popleft()

                # Open folder graph[curr_vertex] to check all connected neighbors
                for neighbor in graph[curr_vertex]:

                    # Case 1: Unvisited neighbor -> mark visited, put on OPPOSITE team
                    if neighbor not in visited:
                        visited.add(neighbor)
                        team[neighbor] = -team[curr_vertex]  # Flips 1 to -1, or -1 to 1
                        queue.append(neighbor)

                    # Case 2: Already visited -> check for same-team clash
                    elif team[neighbor] == team[curr_vertex]:
#                         What (0) saw when painting:      What (1) sees later when popped:
#
#                                [0:RED]                          [0:RED]
#                                /     \                          /     \
#                          [1:BLUE]   [2:BLUE]              [1:BLUE]---- ? [2:BLUE] adjacent cannot be blue
#                          (0 painted both BLUE)            (1 checks edge to 2 -> BOTH BLUE!)

                        return False  # Two connected vertices share a team -> Impossible!

        # Every island was split into Team RED and Team BLUE with zero clashes
        return True
# Adjacency List:              Visual Map:
#   graph[0] -> [1, 3]            (0) ------- (1)
#   graph[1] -> [0, 2]             |           |
#   graph[2] -> [1, 3]             |           |
#   graph[3] -> [0, 2]            (3) ------- (2)
#
# Action:   Start at vertex 0 -> Put on RED (1), add to queue
# Queue:    FRONT -> [ 0 ] <- BACK
# Visited:  { 0 }
# Team:     [ RED,  ?,  ?,  ? ]
#              0    1   2   3
#
# Graph State:
#    [0:RED] ----- (1)
#
#       |           |
#      (3) ------- (2)
#
# Action:   Pop 0 | Check neighbors [1, 3] -> Both unvisited -> Paint BLUE (-1), push 1, 3
# Queue:    FRONT -> [ 1, 3 ] <- BACK
# Visited:  { 0, 1, 3 }
# Team:     [ RED, BLUE,  ?, BLUE ]
#              0    1     2   3
#
# Graph State:
#    [0:RED] --- [1:BLUE]
#
#       |           |
#    [3:BLUE] ---- (2)
#
# Action:   Pop 1 | Neighbor 0 (visited, RED != BLUE -> ok) | Neighbor 2 (new -> RED, push 2)
# Queue:    FRONT -> [ 3, 2 ] <- BACK
# Visited:  { 0, 1, 3, 2 }
# Team:     [ RED, BLUE, RED, BLUE ]
#              0    1     2    3
#
# Graph State:
#    [0:RED] --- [1:BLUE]
#
#       |           |
#    [3:BLUE] -- [2:RED]
#
# Action:   Pop 3 | Neighbors [0, 2] are both visited and both RED (!= BLUE) -> Safe!
# Queue:    FRONT -> [ 2 ] <- BACK       (Shrinking now!)
# Visited:  { 0, 1, 3, 2 }
# Team:     [ RED, BLUE, RED, BLUE ]
#
# Action:   Pop 2 | Neighbors [1, 3] are both visited and both BLUE (!= RED) -> Safe!
# Queue:    FRONT -> [ ] <- BACK         (Empty! While loop finishes)
# Visited:  { 0, 1, 3, 2 }
# Team:     [ RED, BLUE, RED, BLUE ]
