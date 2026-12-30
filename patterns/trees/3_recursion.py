class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 1. HEIGHT (Counts EDGES: empty = -1, single node = 0)
def height(node):
    # Step 1: Base case - no node exists
    if node is None:
        return -1

    # Step 2: Leaf check - no children means 0 edges below
    if node.left is None and node.right is None:
        return 0

    # Step 3: Ask left and right children for their heights
    left_height = height(node.left)
    right_height = height(node.right)

    # Step 4: Pick the taller side and add 1 edge for the current node
    taller_side = max(left_height, right_height)
    current_height = taller_side + 1

    return current_height


# 2. MAX DEPTH - LC 104 (Counts NODES: empty = 0, single node = 1)
def maxDepth(node):
    # Step 1: Base case - empty node adds 0 nodes
    if node is None:
        return 0

    # Step 2: Leaf check - a leaf counts as 1 node
    if node.left is None and node.right is None:
        return 1

    # Step 3: Ask left and right children for their max depths
    left_depth = maxDepth(node.left)
    right_depth = maxDepth(node.right)

    # Step 4: Pick the deeper side and add 1 for the current node
    deeper_side = max(left_depth, right_depth)
    current_depth = deeper_side + 1

    return current_depth

# 3. MIN DEPTH - LC 111 (Counts NODES down to nearest LEAF)
def minDepth(node):

    # Step 1: Empty tree
    if node is None:
        return 0

    # Step 2: Leaf node
    if node.left is None and node.right is None:
        return 1

    # Step 3: Calculate both subtree depths
    left_depth = minDepth(node.left)
    right_depth = minDepth(node.right)

    # Step 4: One child is missing - follow existing child
    if node.left is None or node.right is None:
        return max(left_depth, right_depth) + 1

    # Step 5: Both children exist - choose shorter path
    shorter_side = min(left_depth, right_depth)

    return shorter_side + 1


def diameterOfBinaryTree(root):
    longest_diameter = 0

    def height(node):
        nonlocal longest_diameter

        # Step 1: Base case - empty node
        if node is None:
            return -1

        # Step 2: Leaf check - 0 edges below a leaf
        if node.left is None and node.right is None:
            return 0

        # Step 3: Total edges going down left and right FROM THIS NODE
        left_edges = height(node.left) + 1
        right_edges = height(node.right) + 1

        # Step 4: Path through this node is simply left_edges + right_edges!
        path_through_current = left_edges + right_edges
        longest_diameter = max(longest_diameter, path_through_current)

        # Step 5: Return the single longer side to the parent
        return max(left_edges, right_edges)

    height(root)
    return longest_diameter


def isSameTree(p, q):
    # Step 1: Both empty -> they match!
    if p is None and q is None:
        return True

    # Step 2: Only one is empty, or their values differ -> mismatch!
    if p is None or q is None:
        return False
    if p.val != q.val:
        return False

    # Step 3: Check that left matches left AND right matches right
    left_matches = isSameTree(p.left, q.left)
    right_matches = isSameTree(p.right, q.right)

    return left_matches and right_matches

#           1
#         /   \
#        2     2          --> Values match (2 == 2)
#       / \   / \
#      3   4 4   3
def isSymmetric(root): # mirror lhs=rhs of tree
    # Empty tree is symmetric
    if root is None:
        return True

    # Helper to check if two subtrees are mirrors of each other
    def isMirror(left_node, right_node):
        # Step 1: Both empty -> mirrors!
        if left_node is None and right_node is None:
            return True

        # Step 2: Only one is empty, or values differ -> not mirrors!
        if left_node is None or right_node is None:
            return False
        if left_node.val != right_node.val:
            return False

        # Step 3: Compare outer pair AND inner pair
        outer_matches = isMirror(left_node.left, right_node.right)
        inner_matches = isMirror(left_node.right, right_node.left)

        return outer_matches and inner_matches

    return isMirror(root.left, root.right)

#
#       Before                After
#         4                     4
#        / \                   / \
#       2   7       -->       7   2       // Swap 2 and 7, then swap their children
#      / \ / \               / \ / \
#     1  3 6  9             9  6 3  1

def invertTree(node):
    # Step 1: Base case - nothing to invert
    if node is None:
        return None

    # Step 2: Swap the left and right children of the current node
    temp = node.left
    node.left = node.right
    node.right = temp

    # Step 3: Recursively invert the left and right subtrees
    invertTree(node.left)
    invertTree(node.right)

    return node


def isBalanced(root):
    # Helper returns TWO clear things: (is_this_subtree_balanced, edge_height)
    def check(node):
        # Step 1: Empty node is balanced, and has -1 edge height
        if node is None:
            return (True, -1)

        # Step 2: Leaf node is balanced, and has 0 edge height
        if node.left is None and node.right is None:
            return (True, 0)

        # Step 3: Ask left and right children for both answers
        left_balanced, left_h = check(node.left)
        right_balanced, right_h = check(node.right)

        # Step 4: Calculate total edges down left and right from THIS node
        left_edges = left_h + 1
        right_edges = right_h + 1

        # Step 5: Check if THIS node is balanced:
        #   - Left side must be balanced
        #   - Right side must be balanced
        #   - Height difference must be 0 or 1
        heights_are_close = abs(left_edges - right_edges) <= 1
        current_balanced = left_balanced and right_balanced and heights_are_close

        # Step 6: Calculate current edge height (same as always)
        current_height = max(left_edges, right_edges)

        return (current_balanced, current_height)

    # We only care about the first answer (True/False) at the root
    tree_is_balanced, _ = check(root)
    return tree_is_balanced
#
#                3
#              /   \
#             5     1
#            / \   / \
#           6   2 0   8
#              / \
#             7   4
# Path to 5:
# Path P:  [3, 5]
# Path Q:  [3, 5, 2, 4]
#           ↑  ↑
#           |  |
#        COMMON NODES
#
# Last common node = 5

def lowestCommonAncestor(root, p, q):

    path_p = []
    path_q = []

    def findPath(node, target, path):

        if node is None:
            return False

        # Add current node to path
        path.append(node)

        # Found target
        if node == target:
            return True

        # Search left or right
        if findPath(node.left, target, path):
            return True

        if findPath(node.right, target, path):
            return True

        # Backtrack: remove node if target not found
        path.pop()
        return False

    findPath(root, p, path_p)
    findPath(root, q, path_q)

    # Find last common node
    lca = None

    for a, b in zip(path_p, path_q):
        if a == b:
            lca = a
        else:
            break

    return lca


#              6
#             / \
#            2   8
#           / \
#          0   4
#     path0=[6 2 0]
#     path4=[6 2 4]
#     lca 2: moment divergence of two paths

def lowestCommonAncestor(root, p, q):

    # Both targets are smaller: their paths go LEFT
    if p.val < root.val and q.val < root.val:
        return lowestCommonAncestor(root.left, p, q)

    # Both targets are larger: their paths go RIGHT
    if p.val > root.val and q.val > root.val:
        return lowestCommonAncestor(root.right, p, q)

    # Paths split OR one target is the current node.
    # Therefore, current node is the last common node.
    return root


##subtree
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True

        if p is None or q is None:
            return False

        if p.val != q.val:
            return False

        if self.isSameTree(p.left, q.left) is False:
            return False

        if self.isSameTree(p.right, q.right) is False:
            return False

        return True

    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if subRoot is None:
            return True

        if root is None:
            return False

        if self.isSameTree(root, subRoot):
            return True

        if self.isSubtree(root.left, subRoot):
            return True

        if self.isSubtree(root.right, subRoot):
            return True

        return False

#         return (
#             self.isSubtree(root.left, subRoot) or
#             self.isSubtree(root.right, subRoot)
#         )

class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        all_paths = []
        current_path = []

        def walk(node):
            # Step 1: Dead end (empty child) -> stop
            if node is None:
                return

            # Step 2: Add current node to our path list
            current_path.append(str(node.val))

            # Step 3: Leaf check -> save the completed route
            if node.left is None and node.right is None:
                finished_route = "->".join(current_path)
                all_paths.append(finished_route)

            # Step 4: Explore left and right children
            walk(node.left)
            walk(node.right)

            # Step 5: Undo choice (backtrack) before returning to parent
            current_path.pop()

        walk(root)
        return all_paths


# LC 129 – Sum Root to Leaf Numbers
# walk(root=1, path=[])
#   │
#   ▼
#   ① [1]                   # path = [] + ["1"]  --> ["1"]
#    /   \
#   /     \                 # sends ["1"] left, then ["1"] right
#  ▼       ▼
# ② [2]     ③ [3]           # ③ path = ["1"] + ["3"] --> ["1","3"] --> LEAF: int("13") = 13
#                           # ② path = ["1"] + ["2"] --> ["1","2"] --> LEAF: int("12") = 12
# 12+13=25
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        total_sum = 0

        def walk(node, path):
            nonlocal total_sum

            if node is None:
                return

            # Same building block: create a new path array with this digit
            path = path + [str(node.val)]

            # Leaf check: form the number and add to total_sum
            if node.left is None and node.right is None:
                number = int("".join(path))
                total_sum = total_sum + number
                return

            walk(node.left, path)
            walk(node.right, path)

        walk(root, [])
        return total_sum

# LC 113 – Path Sum II using the exact same path = path + pattern and subscript tree.
# walk(root=5, path=[]) targetsum 22
#   │
#   ▼
#   ① [5]                     # path = [5]
#    /   \
#   ▼     ▼
# ② [4]   ⑤ [8]               # ⑤ path = [5, 8]
#   /       \
#  ▼         ▼
# ③ [11]     ⑥ [4]            # ⑥ path = [5, 8, 4]
#   \         /
#    ▼       ▼
#   ④ [2]   ⑦ [5]             # ⑦ path = [5, 8, 4, 5] -> LEAF! sum = 22 -> SAVE!
#                             # ④ path = [5, 4, 11, 2] -> LEAF! sum = 22 -> SAVE!

class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        all_paths = []

        def walk(node, path):
            if node is None:
                return

            # Same building block: store integer values in a fresh path array
            path = path + [node.val]

            # Leaf check: if the path adds up to targetSum, save it!
            if node.left is None and node.right is None:
                if sum(path) == targetSum:
                    all_paths.append(path)
                return

            walk(node.left, path)
            walk(node.right, path)

        walk(root, [])
        return all_paths

#prefixsum
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        total_paths = 0
        # {running_sum: how_many_times_seen_on_current_branch}
        # 0 is seen 1 time before the root (handles paths starting right at the root)
        seen_sums = {0: 1}

        def walk(node, current_sum):
            nonlocal total_paths

            if node is None:
                return

            # Step 1: Add current node to running total from root
            current_sum = current_sum + node.val

            # Step 2: Check if (current_sum - targetSum) appeared earlier on this branch
            needed_prefix = current_sum - targetSum
            if needed_prefix in seen_sums:
                total_paths = total_paths + seen_sums[needed_prefix]

            # Step 3: Record current_sum before stepping into children
            seen_sums[current_sum] = seen_sums.get(current_sum, 0) + 1

            # Step 4: Explore left and right children
            walk(node.left, current_sum)
            walk(node.right, current_sum)

            # Step 5: Remove current_sum when leaving this node so sibling branches stay clean
            seen_sums[current_sum] = seen_sums[current_sum] - 1 # KEY

        walk(root, 0)
        return total_paths
        ### OR
        # At every node we have complete path from root
        # At every node we can check sum of array is equal to target sum or not
        # reverse sum
# TREE (`targetSum = 8`):
#
#           ① [10]                # path = [10]
#            /    \               # backward (◄──): 10
#           /      \
#      ② [5]        ⑤ [-3]        # ⑤ path = [10, -3]
#        /            \           #    backward (◄──): -3,  -3+10=7
#       /              \
#   ③ [3]               ⑥ [11]    # ⑥ path = [10, -3, 11]
#     /                           #    backward (◄──): 11,  11+(-3)=8 (MATCH! +1),  8+10=18
#    /
# ④ [2]                           # ④ path = [10, 5, 3, 2]
#                                 #    backward (◄──): 2,  2+3=5,  5+5=10,  10+10=20
#
#                                 # ③ path = [10, 5, 3]
#                                 #    backward (◄──): 3,  3+5=8 (MATCH! +1),  8+10=18
#
#                                 # ② path = [10, 5]
#                                 #    backward (◄──): 5,  5+10=15
#         class Solution:
#             def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
#                 total_paths = 0
#
#                 def walk(node, path):
#                     nonlocal total_paths
#
#                     if node is None:
#                         return
#
#                     # 1. Exact same building block: add current node to path
#                     path = path + [node.val]
#
#                     # 2. Check all sub-paths ENDING at this current node (walk backward!)
#                     current_sum = 0
#                     for val in reversed(path):
#                         current_sum = current_sum + val
#                         if current_sum == targetSum:
#                             total_paths = total_paths + 1
#
#                     # 3. Continue down to left and right children (no early return at leaf!)
#                     walk(node.left, path)
#                     walk(node.right, path)
#
#                 walk(root, [])
#                 return total_paths




# Input: [-10, 9, 20, null, null, 15, -5, -2, 6]
# Output: max_sum: 41
#
#                              [-10]
#                        arch = -10 + 9 + 41 = 40
#                        ret  = -10 + max(9, 41) = 31
#                          /                  \
#               (gain = 9) /                    \ (gain = 41)
#                        /                      \
#                     [9]                       [20]  <-- ★ PEAK (max_sum = 41)
#                 arch = 9                  arch = 20 + 21 + 0 = 41
#                 ret  = 9                  ret  = 20 + max(21, 0) = 41
#                                             /        \
#                                (gain = 21) /          \ (gain = 0, dropped -5)
#                                          /            \
#                                       [15]            [-5]
#                                 arch = 15+0+6=21    arch = -5
#                                 ret  = 15+6=21      ret  = -5
#                                   /        \
#            (gain = 0, dropped -2)/          \ (gain = 6)
#                                /            \
#                             [-2]            [6]
#                           arch = -2       arch = 6
#                           ret  = -2       ret  = 6

# Input: root = [-10,9,20,null,null,15,7]
# Output: 42
# Explanation: The optimal path is 15 -> 20 -> 7 with a path sum of 15 + 20 + 7 = 42.
#                        [-10]  <-- Root is EXCLUDED
#                  arch = -10 + 9 + 35 = 34
#                  ret  = -10 + max(9, 35) = 25
#                    /              \
#         (gain = 9) /                \ (gain = 35)
#                  /                  \
#                [9]                  [20]  <-- ★ PEAK (max_sum = 42)
#            arch = 9           arch = 20 + 15 + 7 = 42
#            ret  = 9           ret  = 20 + max(15, 7) = 35
#                                 /          \
#                     (gain = 15) /            \ (gain = 7)
#                               /              \
#                             [15]             [7]
#                         arch = 15        arch = 7
#                         ret  = 15        ret  = 7



#       20
#      /  \
#     15   7
#
# return calculates: 20 + max(15, 7) = 35
# current_arch calculates: 20 + 15 + 7 = 42

• Input: [-5, 50, 60]
• Output: 105


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = float('-inf')

        def dfs(node: Optional[TreeNode]) -> int:
            if not node:
                return 0

            ### go to leaf
            # 1. Max straight gain from left and right subtrees (clamp negatives to 0)
            left_gain = max(dfs(node.left), 0) # this ensure negative is ignored if val < 0 : 0 else val
            right_gain = max(dfs(node.right), 0)

            # 2. Check the "arch" path with `node` as the highest peak
            current_arch = node.val + left_gain + right_gain
            self.max_sum = max(self.max_sum, current_arch)

            # 3. Return the single best straight path up to the parent
            return node.val + max(left_gain, right_gain)

        dfs(root)
        return self.max_sum
