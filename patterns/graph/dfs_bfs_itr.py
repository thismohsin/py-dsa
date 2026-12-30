def dfs_iterative(n: int, edges: list[list[int]]) -> int:
    # Step 1: Build adjacency list (exact same!)
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    # Step 2: Reusable DFS template with `visited` + `stack`
    visited = set()
    components = 0

    for vertex in range(n):
        if vertex in visited:
            continue

        components += 1
        visited.add(vertex)
        stack = [vertex]              # <-- 1. Plain Python list instead of deque()

        while stack:
            curr_vertex = stack.pop() # <-- 2. pop() from TOP (LIFO) instead of popleft()

            for neighbor in graph[curr_vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)  # <-- 3. Push neighbor onto TOP of stack

    return components


from collections import deque

def bfs_iterative(n: int, edges: list[list[int]]) -> int:
    # Step 1: Convert edge list into an undirected adjacency list
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    # Step 2: Reusable BFS template with `visited` + `queue`
    visited = set()
    components = 0

    for vertex in range(n):
        if vertex in visited:
            continue

        # Found a new island -> mark visited and load into queue
        components += 1
        visited.add(vertex)
        queue = deque([vertex])             # <-- 1. deque (FIFO) instead of list

        while queue:
            curr_vertex = queue.popleft()   # <-- 2. popleft() from FRONT (oldest item)

            for neighbor in graph[curr_vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)  # <-- 3. append() to BACK of queue

    return components
