from collections import deque
#*** graph
# graph has adjacency list, see bipartite code for example
# graph_adjacency list: [[1 3][0 2][1][0]]
# graph_vertex:           0    1   2   3
# graph:
#     0 ----- 1
#     |       |
#     3       2


#*** edges
# n=3
# edges = [[0, 1], [1, 2]]
# convert to adjacency list       [[1][0,2][1]]
# graph_vertex=n but not eq edges   0  1    2
#
#
#  for u, v in edges:
#          graph[u].append(v)
#          graph[v].append(u)
#
# Loop Pass 1: Look at the first pair [0, 1]
# graph[0].append(1)
# graph[1].append(0)
# Index:      0       1       2
# graph = [ [ 1 ],  [ 0 ],   [] ]
#             ▲       ▲
#         (added 1) (added 0)
#
# Look at the second pair [1, 2]
# graph[1].append(2)
# graph[2].append(1)
# Index:      0        1         2
# graph = [ [ 1 ],  [ 0, 2 ],  [ 1 ] ]
#                        ▲       ▲
#                    (added 2) (added 1)

#
#
# # 1. Input: 3 nodes (0, 1, 2) and 2 undirected edges
# n = 3
# edges = [[0, 1], [1, 2]]
# # 2. Create 3 empty lists (one for node 0, node 1, and node 2)
# graph = [[] for _ in range(n)]
#
# # 3. Fill in neighbors in both directions
# for u, v in edges:
#     graph[u].append(v)
#     graph[v].append(u)
#
# print(graph)
# # Output: [[1], [0, 2], [1]]

from collections import deque

class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        # Step 1: Convert edge list into an undirected adjacency list
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)  # Undirected = add both directions!

        # Step 2: Standard reusable BFS template
        visited = set()
        components = 0

        for vertex in range(n):
            if vertex in visited:
                continue

            # New unvisited island found!
            components += 1
            visited.add(vertex)
            queue = deque()
            queue.append(vertex)

            while queue:
                curr_vertex = queue.popleft()
                for neighbor in graph[curr_vertex]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)

        return components



def countComponents(total_vertices: int, graph: list[list[int]]) -> int:
    visited = set()
    components = 0

    # Scan every vertex to catch every disconnected island
    for vertex in range(total_vertices):
        if vertex in visited:
            continue

        # Found a new unvisited island! Increment count and explore all of it
        components += 1
        visited.add(vertex)
        queue = deque()
        queue.append(vertex)

        while queue:
            curr_vertex = queue.popleft()
            for neighbor in graph[curr_vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

    return components
