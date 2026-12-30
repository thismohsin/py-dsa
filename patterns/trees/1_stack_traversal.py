# PREORDER (LC 144)         INORDER (LC 94)        POSTORDER via REVERSE (LC 145)
#   Root -> Left -> Right    Left -> Root -> Right     1) Root -> Right -> Left, then Flip
#
# STEP |   PREORDER (LC 144)   |    INORDER (LC 94)    | POSTORDER via REVERSE (LC 145)
# =====+=======================+=======================+===============================
#   1  |          1*           |          (1)          |             1*
#
#      |        /   \          |         /   \         |           /   \
#      |      (2)   (3)        |       (2)   (3)       |         (2)   (3)
#      |                       |      /                |
#      |                       |     4*                |
#      | Out: [1]              | Out: [4]              | Out: [1]
# -----+-----------------------+-----------------------+-------------------------------
#   2  |          1            |          (1)          |             1
#
#      |        /   \          |         /   \         |           /   \
#      |       2*   (3)        |        2*   (3)       |         (2)    3*
#      |      / \              |       / \             |               / \
#      |    (4) (5)            |      4  (5)           |             (6) (7)
#      | Out: [1, 2]           | Out: [4, 2]           | Out: [1, 3]
# -----+-----------------------+-----------------------+-------------------------------
#   3  |          1            |          (1)          |             1
#
#      |        /   \          |         /   \         |           /   \
#      |       2    (3)        |        2    (3)       |         (2)    3
#      |      / \              |       / \             |               / \
#      |     4* (5)            |      4   5*           |             (6)  7*
#      | Out: [1, 2, 4]        | Out: [4, 2, 5]        | Out: [1, 3, 7]
# -----+-----------------------+-----------------------+-------------------------------
#   4  |          1            |          1*           |             1
#
#      |        /   \          |        /   \          |           /   \
#      |       2    (3)        |       2    (3)        |         (2)    3
#      |      / \              |      / \              |               / \
#      |     4   5*            |     4   5             |              6*  7
#      | Out: [1, 2, 4, 5]     | Out: [4, 2, 5, 1]     | Out: [1, 3, 7, 6]
# -----+-----------------------+-----------------------+-------------------------------
#   5  |          1            |          1            |             1
#
#      |        /   \          |        /   \          |           /   \
#      |       2     3*        |       2    (3)        |          2*    3
#      |      / \   / \        |      / \   /          |         / \   / \
#      |     4   5(6) (7)      |     4   5 6*          |       (4) (5)6   7
#      | Out: [1, 2, 4, 5, 3]  | Out: [4, 2, 5, 1, 6]  | Out: [1, 3, 7, 6, 2]
# -----+-----------------------+-----------------------+-------------------------------
#   6  |          1            |          1            |             1
#
#      |        /   \          |        /   \          |           /   \
#      |       2     3         |       2     3*        |          2     3
#      |      / \   / \        |      / \   / \        |         / \   / \
#      |     4   5 6* (7)      |     4   5 6  (7)      |       (4)  5*6   7
#      | Out: [1,2,4,5,3,6]    | Out: [4,2,5,1,6,3]    | Out: [1,3,7,6,2,5]
# -----+-----------------------+-----------------------+-------------------------------
#   7  |          1            |          1            |             1
#
#      |        /   \          |        /   \          |           /   \
#      |       2     3         |       2     3         |          2     3
#      |      / \   / \        |      / \   / \        |         / \   / \
#      |     4   5 6   7*      |     4   5 6   7*      |        4*  5 6   7
#      | Out: [1,2,4,5,3,6,7]  | Out: [4,2,5,1,6,3,7]  | Out: [1,3,7,6,2,5,4]
# =====+=======================+=======================+===============================
# FLIP | (No flip needed)      | (No flip needed)      | Out[::-1]: [4,5,2,6,7,3,1]




        1          --> Row 0 (Left to Right): [1]
      /   \
     2     3       <-- Row 1 (Right to Left): [3, 2]  (Flipped!)
    / \   / \
   4   5 6   7     --> Row 2 (Left to Right): [4, 5, 6, 7]

#subset output: [[1], [3, 2], [4, 5, 6, 7]]
from collections import deque

class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        stack = [root]
        result = []

        while stack:
            curr = stack.pop()            # Pop & record Root immediately
            result.append(curr.val)

            if curr.right:
                stack.append(curr.right)  # Push Right first (bottom)
            if curr.left:
                stack.append(curr.left)   # Push Left second (TOP)

        return result                     # [1, 2, 4, 5, 3, 6, 7]


class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        stack = [root]
        result = []

        while stack:
            curr = stack.pop()            # Pop & record Root immediately
            result.append(curr.val)

            if curr.left:
                stack.append(curr.left)   # Push Left first (bottom)
            if curr.right:
                stack.append(curr.right)  # Push Right second (TOP)

        return result[::-1]               # Flip [1,3,7,6,2,5,4] -> [4,5,2,6,7,3,1]


class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        stack = []
        result = []
        curr = root

        while curr or stack:
            while curr:
                stack.append(curr)        # Bookmark on the way down Left
                curr = curr.left

            curr = stack.pop()            # Left is done -> pop & record Root
            result.append(curr.val)
            curr = curr.right             # Step into Right subtree

        return result                     # [4, 2, 5, 1, 6, 3, 7]



class Solution:

#            1
#           /   \
#          2     3
#         / \   / \
#        4   5 6   7

# #deque line
# [-1-] #init  *L1
#
# [-2- 3] #--pop   *L2
#     L[3 4] #appended by left
#     R[3 4 5]  #appended by right
#
# [-3- 4 5]   *L2
#     L[4 5 6]
#     R[4 5 6 7]
#
# leaf[4 5 6 7] *L3
#     [-4-5-6-7-]
[[1][2 3][4 5 6 7]]
[[L1], [L2], [L3]
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []

        line = deque([root])              # Starts as: [1]
        all_rows = []                     # Starts as: []

        while line:                       # AT ROW 2 START: line = [2, 3]

            # 1. SNAPSHOT THE COUNT: How many people are in line RIGHT NOW?
            people_in_this_row = len(line)# Freezes number: 2 (even though line will grow!)
            current_row = []              # Fresh empty list for Row 2: []

            # 2. THE FOR LOOP: Runs ONLY 2 times (for 2 and 3). Stops before 4!
            for _ in range(people_in_this_row):

                # --- TURN 1 (_ = 0): Serves node 2 ---
                # person = line.popleft()       --> person = 2   | line becomes: [3]
                # current_row.append(2)         --> current_row: [2]
                # line.append(4), line.append(5)--> line becomes: [3, 4, 5]

                # --- TURN 2 (_ = 1): Serves node 3 ---
                # person = line.popleft()       --> person = 3   | line becomes: [4, 5]
                # current_row.append(3)         --> current_row: [2, 3]
                # line.append(6), line.append(7)--> line becomes: [4, 5, 6, 7]

                # --- TURN 3? NO! range(2) IS DONE! ---
                # Loop stops here! Node 4 stays in line for the NEXT while cycle.

                person = line.popleft()
                current_row.append(person.val)
                if person.left:  line.append(person.left)
                if person.right: line.append(person.right)

            # 3. SAVE THIS ROW'S PHOTO
            all_rows.append(current_row)  # all_rows becomes: [[1], [2, 3]]

        return all_rows                   # Final: [[1], [2, 3], [4, 5, 6, 7]]


class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        line = deque([root])              # Waiting line: [1]
        all_rows = []                     # Final 2D answer: []
        level = 0                         # NEW (1/3): Row counter (0, 1, 2...)

        while line:
            people_in_this_row = len(line)
            current_row = []              # Always collects Left -> Right first!

            for _ in range(people_in_this_row):
                person = line.popleft()
                current_row.append(person.val)

                if person.left:
                    line.append(person.left)
                if person.right:
                    line.append(person.right)

            # NEW (2/3): Odd row (1, 3, 5...)? Flip the finished tray backwards!
            if level % 2 == 1:
                current_row.reverse()     # Cycle 2: [2, 3] flips to!

            all_rows.append(current_row)  # C1: [[1]] -> C2: [[1],[3,2]] -> C3: [[1],[3,2],[4,5,6,7]]
            level += 1                    # NEW (3/3): Next row number (0 -> 1 -> 2)

        return all_rows                   # Returns [[1], [3, 2], [4, 5, 6, 7]]



