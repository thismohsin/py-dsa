class Solution:
    #Preserve the Exact Wiring:
    #handle revisited


#    ORIGINAL GRAPH:              CLONED GRAPH (Result):
#      ( 1 ) <===> ( 2 )            ( 1' ) <===> ( 2' )
#
#
#    CALL TREE & HASH MAP TRANSFORMATION:
#
#    1. dfs(Node 1)
#       ├── Not in map! Creates Node(1')
#       ├── Map: { 1 : 1' }                 <-- Marked "visited" immediately!
#       └── Loops neighbors of 1 -> [Node 2]
#            │
#            └── 2. dfs(Node 2)
#                   ├── Not in map! Creates Node(2')
#                   ├── Map: { 1 : 1',  2 : 2' }
#                   └── Loops neighbors of 2 -> [Node 1]
#                        │
#                        └── 3. dfs(Node 1)
#                               └── IN MAP! Returns 1' immediately (Stops cycle!)
#                   │
#                   ├── 2'.neighbors.append(1')   -->  ( 2' ) ---> ( 1' )
#                   └── Returns 2' back to Step 1
#            │
#       ├── 1'.neighbors.append(2')               -->  ( 1' ) ---> ( 2' )
#       └── Returns 1' (Final Answer)

    def cloneGraph(self, start_node: 'Node') -> 'Node':
        if not start_node:
            return None

        # Acts as our 'visited' tracker: { original_node : cloned_node }
        visited_clones = {}

        def clone_dfs(original_node: 'Node') -> 'Node':
            # 1. STOP CONDITION: Already visited/cloned? Return the saved clone!
            if original_node in visited_clones:
                return visited_clones[original_node]

            # 2. CREATE CLONE & MARK VISITED (Before visiting neighbors!)
            cloned_node = Node(original_node.val)
            visited_clones[original_node] = cloned_node

            # 3. CLONE NEIGHBORS & ATTACH THEM
            for original_neighbor in original_node.neighbors:
                cloned_neighbor = clone_dfs(original_neighbor)
                cloned_node.neighbors.append(cloned_neighbor)

            return cloned_node

        return clone_dfs(start_node)
