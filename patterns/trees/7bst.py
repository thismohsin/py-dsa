class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        # Step 1: Dead end - reached bottom without finding val
        if root is None:
            return None

        # Step 2: Exact match - return this node!
        if root.val == val:
            return root

        # Step 3: Target is smaller -> explicitly check left branch
        if val < root.val:
            return self.searchBST(root.left, val)

        # Step 4: Target is larger -> explicitly check right branch
        if val > root.val:
            return self.searchBST(root.right, val)

        # Step 5: Fallback if not found
        return None

class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        collected = []

        def walk(node):
            if node is None:
                return

            # 1. Keep current node if it is inside [low, high]
            if low <= node.val <= high:
                collected.append(node.val)

            # 2. If current node is bigger than low, smaller valid nodes can exist on the LEFT
            if node.val > low:
                walk(node.left)

            # 3. If current node is smaller than high, bigger valid nodes can exist on the RIGHT
            if node.val < high:
                walk(node.right)

        walk(root)
        return sum(collected)

class Solution:
    def getMinimumDifference(self, root: TreeNode | None) -> int:
        values = []

        # Step 1: Inorder traversal (Left -> Root -> Right) builds a sorted list
        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            values.append(node.val)
            inorder(node.right)

        inorder(root)

        # Step 2: Compare every neighboring pair in the sorted list
        min_diff = float("inf")
        for i in range(1, len(values)):
            gap = values[i] - values[i - 1]
            if gap < min_diff:
                min_diff = gap

        return min_diff
class Solution:
    def findTarget(self, root: TreeNode | None, k: int) -> bool:
        values = []

        # Step 1: Inorder traversal (Left -> Root -> Right) gives a sorted list
        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            values.append(node.val)
            inorder(node.right)

        inorder(root)

        # Step 2: Two pointers from both ends of the sorted list
        left = 0
        right = len(values) - 1

        while left < right:
            current_sum = values[left] + values[right]

            if current_sum == k:
                return True

            if current_sum < k:
                left = left + 1

            if current_sum > k:
                right = right - 1

        return False


class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def build(lo, hi):
            # Exact same stopping condition as Binary Search!
            if lo > hi:
                return None

            mid = (lo + hi) // 2
            root = TreeNode(nums[mid])

            root.left = build(lo, mid - 1)     # Left half
            root.right = build(mid + 1, hi)    # Right half

            return root

        return build(0, len(nums) - 1)

class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        values = []

        # Step 1: Collect all nodes in Left -> Root -> Right order
        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            values.append(node.val)
            inorder(node.right)

        inorder(root)

        # Step 2: Check that every number is strictly greater than the previous one
        for i in range(1, len(values)):
            previous = values[i - 1]
            current = values[i]

            if current <= previous:
                return False

        return True
class Solution:
     def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
         # Step 1: Found the empty spot -> create the new node and return it up!
         if root is None:
             return TreeNode(val)

         # Step 2: New value is smaller -> insert into left side and re-attach
         if val < root.val:
             root.left = self.insertIntoBST(root.left, val)

         # Step 3: New value is larger -> insert into right side and re-attach
         if val > root.val:
             root.right = self.insertIntoBST(root.right, val)

         # Step 4: Return current node unchanged so parent stays connected
         return root

class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        values = []

        def inorder(node):
            # Step 1: Stop if empty node
            if node is None:
                return

            # Step 2: Stop early if we already collected k smallest elements
            if len(values) == k:
                return

            # Step 3: Visit smaller numbers on the left
            inorder(node.left)

            # Step 4: Add current node (only if we still need more numbers)
            if len(values) < k:
                values.append(node.val)

            # Step 5: Visit larger numbers on the right (only if we still need more)
            if len(values) < k:
                inorder(node.right)

        inorder(root)

        # k is 1-indexed, so kth smallest is at index k - 1
        return values[k - 1]

class BSTIterator:
    def __init__(self, root: TreeNode | None):
        self.values = []
        self.index = 0
        self.inorder(root)

    def inorder(self, node: TreeNode | None):
        if node is None:
            return

        self.inorder(node.left)
        self.values.append(node.val)
        self.inorder(node.right)

    def next(self) -> int:
        val = self.values[self.index]
        self.index += 1
        return val

    def hasNext(self) -> bool:
        return self.index < len(self.values)

#
# ① AT ROOT:
#    preorder  = [ (3) | 9, 20, 15, 7 ]   --> root = 3, remaining = [ 9, 20, 15, 7 ]
#    inorder   = [  9  | (3) | 15, 20, 7 ]
#    index:         0     1     2   3   4
#                   ▲     ▲     ▲       ▲
#                   0    mid  mid+1    end   (mid = 1, end = 5)
#
#    LHS (0 : mid)     --> left_in  =,          left_pre  = remaining[0:1] = [9]
#    RHS (mid+1 : end) --> right_in =,  right_pre = remaining[1:4] = [20, 15, 7]
#
#                               ① [3]
#                              /     \
#              LHS (0 : mid)  /       \  RHS (mid+1 : end)
#                            ▼         ▼
# ② AT LEFT:                              ③ AT RIGHT:
#    remaining = []                              remaining = [ 15,  7 ]
#    inorder   = [ (9) ]                         inorder   = [ 15 | (20) | 7 ]
#    index:         0                            index:         0     1    2
#                   ▲                                           ▲     ▲    ▲
#                0,mid (mid=0, end=1)                           0    mid mid+1,end (mid=1, end=3)
#    LHS [0:0] = []  |  RHS [1:1] = []           LHS [0:1] = [15]  |  RHS [2:3] = [7]
#         /    \                                      /                  \
#        ▼      ▼                                    ▼                    ▼
#      None    None                           ④ AT:             ⑤ AT:
#                                          inorder = [(15)]       inorder = [(7)]
#                                           (mid=0, end=1)         (mid=0, end=1)
#                                             /        \             /        \
#                                            ▼          ▼           ▼          ▼
#                                          None       None        None       None
# Preorder and Inorder
def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
    # INPUTS arriving at Iteration ①:
    # preorder = [3, 9, 20, 15, 7]
    # inorder  = [9, 3, 15, 20, 7]

    if len(preorder) == 0 or len(inorder) == 0:     # len is 5 -> False, keep going
        return None

    # Step 1: Pop off the first number of preorder to make the Root
    root_val = preorder[0]                          # root_val  = 3
    remaining = preorder[1:]                        # remaining = [9, 20, 15, 7]
    root = TreeNode(root_val)                       # root      = Node(3)

    # Step 2: Find where 3 sits inside inorder = [9, 3, 15, 20, 7]
    mid = inorder.index(root_val)                   # mid       = 1

    # Step 3: Slice inorder around mid (skipping index 1 where 3 sits)
    left_inorder = inorder[0:mid]                   # inorder[0:1] -> [9]
    right_inorder = inorder[mid + 1:]               # inorder[2:]  -> [15, 20, 7]

    # Step 4: Slice remaining = [9, 20, 15, 7] at mid = 1
    left_preorder = remaining[0:mid]                # remaining[0:1] -> [9]
    right_preorder = remaining[mid:]                # remaining[1:]  -> [20, 15, 7]

    # Step 5: Send left slices to build root.left, right slices to build root.right
    root.left = self.buildTree(left_preorder, left_inorder)     # calls buildTree([9], [9])           -> returns Node(9)
    root.right = self.buildTree(right_preorder, right_inorder)  # calls buildTree([20, 15, 7], [15, 20, 7]) -> returns Node(20)

    # Step 6: Return finished root Node(3) with .left = Node(9) and .right = Node(20)
    return root

#
# ① AT ROOT:
#    postorder = [ 9, 15, 7, 20 | (3) ]   --> root = 3 (from END!), remaining = [ 9, 15, 7, 20 ]
#    inorder   = [ 9  | (3) | 15, 20, 7 ]
#    index:        0     1     2   3   4
#                  ▲     ▲     ▲       ▲
#                  0    mid  mid+1    end   (mid = 1, end = 5)
#
#    LHS (0 : mid)     --> left_in  =,          left_post  = remaining[0:1] = [9]
#    RHS (mid+1 : end) --> right_in =,  right_post = remaining[1:4] = [15, 7, 20]
#
#                               ① [3]
#                              /     \
#              LHS (0 : mid)  /       \  RHS (mid+1 : end)
#                            ▼         ▼
# ② AT LEFT:                              ③ AT RIGHT:
#    remaining = []                              remaining = [ 15,  7 ]
#    inorder   = [ (9) ]                         inorder   = [ 15 | (20) | 7 ]
#    index:         0                            index:         0     1    2
#                   ▲                                           ▲     ▲    ▲
#                0,mid (mid=0)                                  0    mid mid+1,end (mid=1)
#         /    \                                      /                  \
#        ▼      ▼                                    ▼                    ▼
#      None    None                           ④ AT:             ⑤ AT:
#                                          inorder = [(15)]       inorder = [(7)]
#                                             /        \             /        \
#                                            ▼          ▼           ▼          ▼
#                                          None       None        None       None


class Solution:
    def buildTree(self, postorder: list[int], inorder: list[int]) -> TreeNode | None:
        # INPUTS arriving at Iteration ①:
        # postorder = [9, 15, 7, 20, 3]
        # inorder   = [9, 3, 15, 20, 7]

        # Base case: empty list -> no node
        if len(postorder) == 0 or len(inorder) == 0:        # len is 5 -> False, keep going
            return None

        # Step 1: Pop off the LAST number of postorder to make the Root
        root_val = postorder[-1]                            # root_val  = 3
        remaining = postorder[:-1]                          # remaining = [9, 15, 7, 20]
        root = TreeNode(root_val)                           # root      = Node(3)

        # Step 2: Find where 3 sits inside inorder = [9, 3, 15, 20, 7]
        mid = inorder.index(root_val)                       # mid       = 1

        # Step 3: Slice inorder around mid (skipping index 1 where 3 sits)
        left_inorder = inorder[0:mid]                       # inorder[0:1] -> [9]
        right_inorder = inorder[mid + 1:]                   # inorder[2:]  -> [15, 20, 7]

        # Step 4: Slice remaining = [9, 15, 7, 20] at mid = 1
        left_postorder = remaining[0:mid]                   # remaining[0:1] -> [9]
        right_postorder = remaining[mid:]                   # remaining[1:]  -> [15, 7, 20]

        # Step 5: Pass postorder FIRST and inorder SECOND in recursive calls
        root.left = self.buildTree(left_postorder, left_inorder)      # calls buildTree([9], [9])               -> returns Node(9)
        root.right = self.buildTree(right_postorder, right_inorder)   # calls buildTree([15, 7, 20], [15, 20, 7]) -> returns Node(20)

        # Step 6: Return finished root Node(3) with .left = Node(9) and .right = Node(20)
        return root




