# # The ask of N-Queens ([LC 51]) is:
# # Given an n × n chessboard, place n chess queens on the board
# # so that NO two queens can attack each other, and return all valid board layouts.
# #
# # 1. Same horizontal row (—)
# # 2. Same vertical column (|)
# # 3. Same diagonal (/ or \)
# #
# # n=4 4x4
# #
# # Solution 1:               Solution 2:
# #   . Q . .                   . . Q .
# #   . . . Q                   Q . . .
# #   Q . . .                   . . . Q
# #   . . Q .                   . Q . .
# #
# # ("Q" = Queen, "." = Empty square)
# # No two Qs are in the same row
# # No two Qs are in the same column
# # No two Qs line up diagonally.
#
# #################
# board = [
# #   col0 col1  col2
#     ["A", "B", "C"],  # Row 0
#     ["D", "E", "F"],  # Row 1
#     ["G", "H", "I"]   # Row 2
# ]
# # print(board[r][c])
# # print(board[1][0])  # R1C0=D # Goes to Row 1 (["D", "E", "F"]), then index 0 -> "D"
# # D
# # print(board[0][1])  # R0C1=B #Goes to Row 0 (["A", "B", "C"]), then index 1 -> "B"
# # B
#
#
# # ["."] * 3
# # Result:  ['.', '.', '.']
#
# # [["."] * 3]
# # Result:  [['.', '.', '.']]
#
# # **
# # Pitfall: All rows share the same memory reference
# # bad_board = [["."] * 3] * 3
# # Result: [
# #           ['.', '.', '.'],
# #           ['.', '.', '.'],
# #           ['.', '.', '.']
# #         ]
#
# # **
# # Safe: Each row is an independent list
# # good_board = [ (["."]*3)  for _ in range(3)]
# # good_board[0][0] = "X"
# # Result: [
# #             ['X', '.', '.'],
# #             ['.', '.', '.'],
# #             ['.', '.', '.']
# #         ]
#
#
# #Daigonal logic
# # r-c \
# # r+c /
# given
#       c=0     c=1     c=2     c=3
#     +-------+-------+-------+-------+
# r=0 | (0,0) | (0,1) | (0,2) | (0,3) |
#     +-------+-------+-------+-------+
# r=1 | (1,0) | (1,1) | (1,2) | (1,3) |
#     +-------+-------+-------+-------+
# r=2 | (2,0) | (2,1) |  [Q]  | (2,3) |  <-- Queen at (2, 2)
#     +-------+-------+-------+-------+
# r=3 | (3,0) | (3,1) | (3,2) | (3,3) |
#     +-------+-------+-------+-------+
#
# # for  r-c \ => 0 0 0 pattern etc
#       c=0     c=1     c=2     c=3
#     +-------+-------+-------+-------+
# r=0 |  \0/  |  -1   |  -2   |  -3   |   0 - 0 = 0
#     +-------+-------+-------+-------+
# r=1 |   1   |  \0/  |  -1   |  -2   |   1 - 1 = 0
#     +-------+-------+-------+-------+
# r=2 |   2   |   1   |  [0]  |  -1   |   2 - 2 = 0  <-- [Q]
#     +-------+-------+-------+-------+
# r=3 |   3   |   2   |   1   |  \0/  |   3 - 3 = 0
#     +-------+-------+-------+-------+
#
# # for  r+c / => see 4 4 4 pattern etc
#       c=0     c=1     c=2     c=3
#     +-------+-------+-------+-------+
# r=0 |   0   |   1   |   2   |   3   |   (0 + 4 = 4 is off-board)
#     +-------+-------+-------+-------+
# r=1 |   1   |   2   |   3   |  /4\  |   1 + 3 = 4
#     +-------+-------+-------+-------+
# r=2 |   2   |   3   |  [4]  |   5   |   2 + 2 = 4  <-- [Q]
#     +-------+-------+-------+-------+
# r=3 |   3   |  /4\  |   5   |   6   |   3 + 1 = 4
#     +-------+-------+-------+-------+
#
# def solveNQueens(n: int) -> list[list[str]]:
#     # Start with an empty n x n chessboard
#     board = [["."] * n for _ in range(n)]
#     results = []
#
#     # row horizonal safe?
#     def is_row_safe(row: int) -> bool:
#         for c in range(len(row): #[....]   also, len(row)==n
#             if board[row][c] == "Q":
#                 return False
#         return True
#
#     # col vertical safe?
#     def is_col_safe(row: int, col: int) -> bool:
#         for r in range(row):             #[.]
#             if board[r][col] == "Q":     #[.]
#                 return False
#         return True
#
#     # handle \ diagonal axis
#     def is_backslash_diag_safe(row: int, col: int) -> bool:
#         # 1. Go UP-LEFT (↖)
#         r, c = row - 1, col - 1
#         while r >= 0 and c >= 0:
#             if board[r][c] == "Q":
#                 return False
#             r -= 1
#             c -= 1
#
#         # 2. Go DOWN-RIGHT (↘)
#         r, c = row + 1, col + 1
#         while r < n and c < n:
#             if board[r][c] == "Q":
#                 return False
#             r += 1
#             c += 1
#
#         return True
#
#     # handle / diagonal axis
#     def is_slash_diag_safe(row: int, col: int) -> bool:
#         # 1. Go UP-RIGHT (↗)
#         r, c = row - 1, col + 1
#         while r >= 0 and c < n:
#             if board[r][c] == "Q":
#                 return False
#             r -= 1
#             c += 1
#
#         # 2. Go DOWN-LEFT (↙)
#         r, c = row + 1, col - 1
#         while r < n and c >= 0:
#             if board[r][c] == "Q":
#                 return False
#             r += 1
#             c -= 1
#
#         return True
#
#         def is_queen_safe(board: list[list[str]], row: int, col: int) -> bool:
#             n = len(board)
#
#             # All 8 directions: (row_step, col_step)
#             directions = [
#                 (-1,  0),  # Up
#                 ( 1,  0),  # Down
#                 ( 0, -1),  # Left
#                 ( 0,  1),  # Right
#                 (-1, -1),  # Up-Left    (\)
#                 ( 1,  1),  # Down-Right (\)
#                 (-1,  1),  # Up-Right   (/)
#                 ( 1, -1),  # Down-Left  (/)
#             ]
#
#             for dr, dc in directions:
#                 r, c = row + dr, col + dc        # Take 1 step in this direction
#                 while 0 <= r < n and 0 <= c < n: # Universal boundary check
#                     if board[r][c] == "Q":
#                         return False
#                     r += dr                      # Keep moving along the same ray
#                     c += dc
#
#             return True
#
#
#


class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        board = [["."] * n for _ in range(n)]
        results = []

        # 8-Direction Ray-Casting Safety Check
        def is_queen_safe(row: int, col: int) -> bool:
            directions = [
                (-1,  0),  # Up
                ( 1,  0),  # Down
                ( 0, -1),  # Left
                ( 0,  1),  # Right
                (-1, -1),  # Up-Left    (\)
                ( 1,  1),  # Down-Right (\)
                (-1,  1),  # Up-Right   (/)
                ( 1, -1),  # Down-Left  (/)
            ]

            for dr, dc in directions:
                r, c = row + dr, col + dc
                while 0 <= r < n and 0 <= c < n:
                    if board[r][c] == "Q":
                        return False
                    r += dr
                    c += dc
            return True

        # ------------------------------------------------------------------
        # FUNCTION 2: Recursively places the remaining queens (Row 1 -> n-1)
        # ------------------------------------------------------------------
        def handle_next_queen(row: int) -> None:
#             4x4 u can place 4 queen, 8x8 u can place 8 queen, so row==n means all queens placed
            if row == n:                                         # Base case: all remaining queens placed!
                results.append(["".join(r) for r in board])
                return

            #if (row < n ):# u can put this check
            for col in range(n):
                if is_queen_safe(row, col):
                    board[row][col] = "Q"                        # 1. CHOOSE: place next queen
                    handle_next_queen(row + 1)                   # 2. RECURSE: move to row + 1
                    board[row][col] = "."                        # 3. UNCHOOSE: remove queen on return

        # ------------------------------------------------------------------
        # FUNCTION 1: Explicitly places the FIRST queen on Row 0 (starts at 0,0)
        # ------------------------------------------------------------------

        # this function handle zeroth row only and hand over to next
        def place_queen_0() -> None:
            # try every possible of placing queen on row0 and any column
            for col in range(n):                                 # Starts at (0, 0), then (0, 1), (0, 2)...
                board[0][col] = "Q"                              # 1. CHOOSE: place Queen #1 at (0, col)
                handle_next_queen(1)                              # 2. DELEGATE: handle Row 1 onward
                board[0][col] = "."                              # 3. UNCHOOSE: remove Queen #1

        place_queen_0()
        return results
