# ISLAND
#       Col 0   Col 1   Col 2   Col 3
#     +-------+-------+-------+-------+
# R 0 |   1   |   0   |   0   |   0   |  <-- Island A (Size 1)
#     +-------+-------+-------+-------+
# R 1 |   0   |   1   |   1   |   0   |  <-- Island B (Size 4)
#     +-------+-------+-------+-------+
# R 2 |   0   |   1   |   1   |   0   |
#     +-------+-------+-------+-------+
#
# grid:                 visited:              max_area = 0
# [ 1, 0, 0, 0 ]        [ F, F, F, F ]
# [ 0, 1, 1, 0 ]        [ F, F, F, F ]
# [ 0, 1, 1, 0 ]        [ F, F, F, F ]
#
#
# 1. Marks (0, 0) as True (T):
#    visited:
#    [ T, F, F, F ]
#    [ F, F, F, F ]
#    [ F, F, F, F ]
#
# ##### Call 0: get_area(0, 0) -> Marks (0, 0) = T
# 2. Checks 4 neighbors from (0, 0):
#    - Up    (-1, 0) -> Out of bounds! Returns 0
#    - Down  ( 1, 0) -> Water (0)!     Returns 0
#    - Left  ( 0,-1) -> Out of bounds! Returns 0
#    - Right ( 0, 1) -> Water (0)!     Returns 0
#
# 3. Total for Island A = 1 (self) + 0 + 0 + 0 + 0 = 1
# 4. Updates max_area = max(0, 1) ---> max_area is now 1
#
# #####
#           grid (Original Map - Never Changes)          visited (Memory Tracker)
#          -------------------------------------        --------------------------
#            Col 0   Col 1   Col 2   Col 3                Col 0   Col 1   Col 2   Col 3
#          +-------+-------+-------+-------+            +-------+-------+-------+-------+
#    Row 0 |   1   |   0   |   0   |   0   |            |   T   |   F   |   F   |   F   |
#          +-------+-------+-------+-------+            +-------+-------+-------+-------+
#    Row 1 |   0   |  [1]  |   1   |   0   |            |   F   |  [F]  |   F   |   F   |
#          +-------+-------+-------+-------+            +-------+-------+-------+-------+
#    Row 2 |   0   |   1   |   1   |   0   |            |   F   |   F   |   F   |   F   |
#          +-------+-------+-------+-------+            +-------+-------+-------+-------+

# Call 1: get_area(1, 1) -> Marks (1, 1) = T
#   ├── Up (0, 1)    -> Water (0) -> returns 0
#   ├── Down (2, 1)  -> LAND! Marks (2, 1) = T
#   │     ├── Up (1, 1)    -> Already T! -> returns 0
#   │     ├── Down (3, 1)  -> Out of bounds -> returns 0
#   │     ├── Left (2, 0)  -> Water (0) -> returns 0
#   │     └── Right (2, 2) -> LAND! Marks (2, 2) = T
#   │           ├── Up (1, 2)    -> LAND! Marks (1, 2) = T (all its neighbors return 0)
#   │           └── (other neighbors return 0)
#   ├── Left (1, 0)  -> Water (0) -> returns 0
#   └── Right (1, 2) -> Already T! -> returns 0
#           BEFORE get_area(1, 1)                   AFTER get_area(1, 1)
#          -----------------------                 ----------------------
#
# visited:   Col 0  Col 1  Col 2  Col 3           Col 0  Col 1  Col 2  Col 3
#          +------+------+------+------+          +------+------+------+------+
#    Row 0 |  T   |  F   |  F   |  F   |          |  T   |  F   |  F   |  F   |
#          +------+------+------+------+          +------+------+------+------+
#    Row 1 |  F   | [F]  |  F   |  F   |   ===>   |  F   | [T]  | [T]  |  F   |
#          +------+------+------+------+          +------+------+------+------+
#    Row 2 |  F   |  F   |  F   |  F   |          |  F   | [T]  | [T]  |  F   |
#          +------+------+------+------+          +------+------+------+------+
#
# max_area:             1                                       4
#
#
# Total for Island B = 4
# Updates max_area = max(1, 4) ---> max_area is now 4

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

#        2D boolean matrix matching grid size (all False initially)
#        visited = [[False for _ in range(cols)] for _ in range(rows)]

        visited = []

        for r in range(rows): #[[]..[]]
            row = []
            for c in range(cols): #[[..]]
                row.append(False) #row_0 = [False, False, False]
            visited.append(row) #[[False, False, False]]

        max_area = 0

# GRID:               FINAL VISITED:
# [ 1, 1 ]            [ T, T ]
# [ 1, 0 ]            [ T, F ]   <-- (1,1) stays F (water)
#
#
# CALL TREE (Start at 0,0):
#
#                  get_area(0, 0)  [Marks T]
#                 /      |       \        \
#               up      down     left     right
#               /        |         \        \
#          (-1,0)     (1,0)       (0,-1)   (0,1)
#          Bounds     [Marks T]   Bounds   [Marks T]
#            =0      /  |  \  \     =0    /  |  \  \
#                   u   d   l  r         u   d   l  r
#
#                   |   |   |  |         |   |   |  |
#                (0,0)(2,0)(1,-1)(1,1) (-1,1)(1,1)(0,0)(0,2)
#                Vis  Bnd  Bnd   Water  Bnd  Water Vis  Bnd
#                 0    0    0     0      0    0     0    0
#                   \   |   |  /         \   |   |  /
#                    \  |   | /           \  |   | /
#                 1 + 0+0+0+0 = 1       1 + 0+0+0+0 = 1
#
#                        |                     |
#                        +----------+----------+
#                                   |
#                                   v
#                      (0,0) Total: 1 + 0 + 1 + 0 + 1 = 3

        def get_area(r: int, c: int) -> int:
            # 1. STOP CONDITION: Out of bounds, water (0), or already visited
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return 0
            if grid[r][c] == 0 or visited[r][c] == True:
                return 0

            # 2. MARK VISITED in our separate matrix (grid stays untouched!)
            visited[r][c] = True

            # 3. COUNT SELF (1) + ALL 4 NEIGHBORS
            up    = get_area(r - 1, c)
            down  = get_area(r + 1, c)
            left  = get_area(r, c - 1)
            right = get_area(r, c + 1)

            return 1 + up + down + left + right

        # Main Loop: Scan every cell on the map
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and visited[r][c] == False:
                    area = get_area(r, c)
                    #Call 0: get_area(0, 0) -> Marks (0, 0) = T
                    #Call 1: get_area(1, 1) -> Marks (1, 1) = T
                    max_area = max(max_area, area)

        return max_area
