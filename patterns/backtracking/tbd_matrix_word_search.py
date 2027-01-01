# input: board = [["A", "B"],    word = "ABCE"   (len = 4)
#                 ["D", "E"]]    (Wait: let's use [["A", "B"], ["E", "C"]] so "ABCE" connects!)
#
# Grid coordinates:
#        col 0   col 1
# row 0:  "A"     "B"
# row 1:  "E"     "C"
#
# output: True  (Path: (0,0)'A' -> (0,1)'B' -> (1,1)'C' -> (1,0)'E')
# ###
# index       = current character index we are trying to match in `word` (0 -> 1 -> 2 -> 3 -> 4)
# state       = current path on grid (tracked via `index` + temporarily marking visited cells with "#")
# is_complete : index == len(word)  (all 4 letters matched -> return True immediately!)
# pruning     : 1) Out of bounds: r < 0 or r >= ROWS or c < 0 or c >= COLS -> return False
#               2) Mismatch or already visited: board[r][c] != word[index]   -> return False ("#" never matches!)
# ###

# ===========================================================================================================================================================
# 1. EXTRA-WIDE CALL-STACK TREE: Starting at (0, 0) for word = "ABCE"
#    • Every [L#] box = ONE actual call to backtrack(r, c, index)
#    • Order of 4 directions tried at every valid cell: 1. Down (r+1,c) | 2. Up (r-1,c) | 3. Right (r,c+1) | 4. Left (r,c-1)
# ===========================================================================================================================================================
#
#                                                                          [L0: ROOT CALL]
#                                                                    backtrack(r=0, c=0, index=0)
#                                                                 board[0][0] == 'A' == word[0] -> MATCH!
#                                                                 ① CHOOSE: mark board[0][0] = '#'
#                                                                 ⑬ UNCHOOSE: restore board[0][0] = 'A' ▲
#                              ___________________________________________/      |       |      \___________________________________________
#                             /                                                  |       |                                                  \
#   ② Down (1,0) ▼           /                         ③ Up (-1,0) ▼             |       | ④ Right (0,1) ▼                                   \ (short-circuits
#   board[1][0]='E' != 'B'  /                          out of bounds!            |       | board[0][1]='B' == word[1]                         \  True before Left)
#   [MISMATCH -> False]    X                           [PRUNED -> False]         X       | ⑤ CHOOSE: mark board[0][1] = '#'                     \
#                                                                                        | ⑫ UNCHOOSE: restore board[0][1] = 'B' ▲
#                                                                                        v
#                                                                        +-------------------------------+
#                                                                        |       [L1: at (0, 1)]         |
#                                                                        |  backtrack(r=0, c=1, index=1) |
#                                                                        |  Grid: [['#', '#'],           |
#                                                                        |         ['E', 'C']]           |
#                                                                        +-------------------------------+
#                                                                       /          |          |          \
#                                           ⑥ Down (1,1) ▼             /   Up (-1,1) |   Right (0,2)|   Left (0,0)
#                                           board[1][1]='C' == word[2]/    (out of   |   (out of    |   board[0][0]='#' != 'C'
#                                           ⑦ CHOOSE: board[1][1]='#'/     bounds)   |   bounds)    |   [VISITED -> False]
#                                           ⑪ UNCHOOSE: restore 'C' ▲                |              |
#                                                  |                                 |              |
#                                                  v                                 |              |
#                                  +-------------------------------+                 |              |
#                                  |       [L2: at (1, 1)]         |                 |              |
#                                  |  backtrack(r=1, c=1, index=2) |                 |              |
#                                  |  Grid: [['#', '#'],           |                 |              |
#                                  |         ['E', '#']]           |                 |              |
#                                  +-------------------------------+                 |              |
#                                 /          |          |          \                 |              |
#          Down (2,1) ▼          /   Up (0,1)▼  Right (1,2)▼        \ ⑧ Left (1,0) ▼ |              |
#          (out of bounds)      /    '#'!='E'   (out of bounds)      \ board[1][0]='E' == word[3]   |
#                X             X      [VISITED]       X               \ ⑨ CHOOSE: board[1][0]='#'   |
#                                                                      \ ⑩b UNCHOOSE: restore 'E' ▲ |
#                                                                       v
#                                                       +-------------------------------+
#                                                       |       [L3: at (1, 0)]         |
#                                                       |  backtrack(r=1, c=0, index=3) |
#                                                       |  Grid: [['#', '#'],           |
#                                                       |         ['#', '#']]           |
#                                                       +-------------------------------+
#                                                                       |
#                                                       Calls Down (2,0, index=4) ──► [L4: BASE CASE!]
#                                                       index == 4 == len("ABCE") ──► returns True! ▲

# ===========================================================================================================================================================
# 2. VERTICAL EXECUTION TRACE
# ===========================================================================================================================================================
#
# OUTER SCAN: Loops through every cell (r, c) to find starting letter 'A':
#
# START at (0, 0), index = 0 (looking for 'A'):
# ├── board[0][0] == 'A' -> MATCH! Mark board[0][0] = '#'
# │   ├── Try Down  (1, 0, idx=1): board[1][0] is 'E' != 'B' ──► False
# │   ├── Try Up   (-1, 0, idx=1): out of bounds ──► False
# │   └── Try Right (0, 1, idx=1): board[0][1] == 'B' -> MATCH! Mark board[0][1] = '#'
# │       └── Try Down (1, 1, idx=2): board[1][1] == 'C' -> MATCH! Mark board[1][1] = '#'
# │           ├── Try Down  (2, 1, idx=3): out of bounds ──► False
# │           ├── Try Up    (0, 1, idx=3): board[0][1] is '#' (already visited!) ──► False
# │           ├── Try Right (1, 2, idx=3): out of bounds ──► False
# │           └── Try Left  (1, 0, idx=3): board[1][0] == 'E' -> MATCH! Mark board[1][0] = '#'
# │               └── Calls (2, 0, idx=4) ──► BASE CASE HIT (index == 4 == len("ABCE")) ──► returns True!
# │               ◄── UNCHOOSE: restore board[1][0] = 'E'
# │           ◄── UNCHOOSE: restore board[1][1] = 'C'
# │       ◄── UNCHOOSE: restore board[0][1] = 'B'
# │   ◄── UNCHOOSE: restore board[0][0] = 'A'  (Grid is completely restored to original!)
# │
# END: return True!

# ===========================================================================================================================================================
# 3. STATE VISITS & GRID TRACE
# ===========================================================================================================================================================
#
# path visits        : (0,0)'A' -> (0,1)'B' -> (1,1)'C' -> (1,0)'E' -> idx==4 [TRUE!]
# grid markers       : [['A','B'],['E','C']] -> [['#','B'],['E','C']] -> [['#','#'],['E','C']]
#                                            -> [['#','#'],['E','#']] -> [['#','#'],['#','#']]
#                      (unwinds & restores all '#' back to [['A','B'],['E','C']] on return!)
#
# result condition   : index == len(word) (4)  --> returns True immediately (short-circuits remaining branches)

def exist(board: list[list[str]], word: str) -> bool:
    ROWS, COLS = len(board), len(board[0])

    def backtrack(r: int, c: int, index: int) -> bool:
        if index == len(word):                               # Base case: matched all characters in word!
            return True

        if (r < 0 or r >= ROWS or                            # Prune 1: out of grid bounds
            c < 0 or c >= COLS or
            board[r][c] != word[index]):                     # Prune 2: wrong letter OR '#' (already visited)
            return False

        temp = board[r][c]                                   # Save original char so we can restore it later
        board[r][c] = "#"                                    # 1. CHOOSE: mark cell as visited on current path

        found = (backtrack(r + 1, c, index + 1) or           # 2. RECURSE: explore all 4 neighbors (Down, Up, Right, Left)
                 backtrack(r - 1, c, index + 1) or           #    (`or` short-circuits immediately if any path returns True!)
                 backtrack(r, c + 1, index + 1) or
                 backtrack(r, c - 1, index + 1))

        board[r][c] = temp                                   # 3. UNCHOOSE: restore original char on unwind
        return found
