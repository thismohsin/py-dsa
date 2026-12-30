class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []

        def dfs(node):
            if not node: return

            result.append(node.val)   # 1. ROOT (first!)
            dfs(node.left)            # 2. LEFT
            dfs(node.right)           # 3. RIGHT

        dfs(root)
        return result                 # Output: [1, 2, 4, 5, 3, 6, 7]

class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []

        def dfs(node):
            if not node: return

            dfs(node.left)            # 1. LEFT
            result.append(node.val)   # 2. ROOT (middle!)
            dfs(node.right)           # 3. RIGHT

        dfs(root)
        return result                 # Output: [4, 2, 5, 1, 6, 3, 7]

class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []

        def dfs(node):
            if not node: return

            dfs(node.left)            # 1. LEFT
            dfs(node.right)           # 2. RIGHT
            result.append(node.val)   # 3. ROOT (last!)

        dfs(root)
        return result                 # Output: [4, 5, 2, 6, 7, 3, 1]



class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # Plain dictionary: key = row number (0, 1, 2...), value = list of numbers
        level_map = {}

        def dfs(node, level):
            if not node:
                return

            # 1. If we haven't seen this row number yet, create an empty list for it
            if level not in level_map:
                level_map[level] = []

            # 2. Drop this node's value into its row list
            level_map[level].append(node.val)

            # 3. Visit Left and Right kids on the next level down
            dfs(node.left, level + 1)
            dfs(node.right, level + 1)

        dfs(root, 0)

        # level_map is {0:, 1:, 2:}
        # Return just the grouped row lists -> [[1], [2, 3], [4, 5, 6, 7]]
        return list(level_map.values())



class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        level_map = {}  # Key = row number (0, 1, 2...), Value = list of nodes on that row

        def dfs(node, level):
            if not node:
                return

            # 1. Create the empty list if this is our first time on this row
            if level not in level_map:
                level_map[level] = []

            # 2. Even row (0, 2, 4...): add to the BACK (Left -> Right)
            if level % 2 == 0:
                level_map[level].append(node.val)
            # 3. Odd row (1, 3, 5...): insert at index 0 / FRONT (Right -> Left!)
            else:
                level_map[level].insert(0, node.val) #reverse logic

            dfs(node.left, level + 1)
            dfs(node.right, level + 1)

        dfs(root, 0)

        # level_map is {0:, 1:, 2:}
        return list(level_map.values())

