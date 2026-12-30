from collections import deque
#
# Minute 0 (Start)         Minute 1                 Minute 2                 Minute 3
# [ 2, 1, 1 ]              [ 2, 2, 1 ]              [ 2, 2, 2 ]              [ 2, 2, 2 ]
# [ 1, 1, 0 ]     ===>     [ 2, 1, 0 ]     ===>     [ 2, 2, 0 ]     ===>     [ 2, 2, 0 ]
# [ 0, 1, 1 ]              [ 0, 1, 1 ]              [ 0, 2, 1 ]              [ 0, 2, 2 ]
#
# Fresh left: 6            Fresh left: 4            Fresh left: 2            Fresh left: 0 (Done!)

# ================================================================================
# MINUTE 0 (Initial Scan)
# ================================================================================
# GRID:                 QUEUE (To process):          COUNTERS:
# [ 2, 1, 0 ]           [ (0,0) ]                    minutes     = 0
# [ 1, 1, 0 ]                                        fresh_count = 3
#
# ================================================================================
# MINUTE 1 (Pop 1 item from Queue: (0,0) infects Right & Down)
# ================================================================================
#   (0,0) checks 4 sides:
#    ├── Right (0,1) is '1' -> Rots to '2'! Push (0,1) to Queue
#    └── Down  (1,0) is '1' -> Rots to '2'! Push (1,0) to Queue
#
# GRID:                 QUEUE (For Minute 2):        COUNTERS:
# [ 2, 2, 0 ]           [ (0,1), (1,0) ]             minutes     = 1
# [ 2, 1, 0 ]                                        fresh_count = 1  (3 - 2)
#
# ================================================================================
# MINUTE 2 (Pop 2 items from Queue: (0,1) and (1,0) both reach (1,1))
# ================================================================================
#   1. Pop (0,1):
#      └── Down (1,1) is '1' -> Rots to '2'! Push (1,1) to Queue
#   2. Pop (1,0):
#      └── Right (1,1) is ALREADY '2' -> Ignored!
#
# GRID:                 QUEUE (For Minute 3):        COUNTERS:
# [ 2, 2, 0 ]           [ (1,1) ]                    minutes     = 2
# [ 2, 2, 0 ]                                        fresh_count = 0  (1 - 1)
#
# ================================================================================
# STOP! (fresh_count == 0)  --->  Returns minutes = 2
# ================================================================================

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        queue = deque()
        fresh_count = 0

        # ==========================================
        # LAYER 1: SCAN THE MAP
        # ==========================================
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh_count += 1

        if fresh_count == 0:
            return 0

        # ==========================================
        # LAYER 2: HELPER TO INFECT 4 NEIGHBORS
        # ==========================================
        def rot_neighbors(r: int, c: int) -> int:
            newly_rotted = 0
            neighbors = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]

            for nr, nc in neighbors:
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2          # Mark visited (rot it)
                    queue.append((nr, nc))    # Add to queue for next minute
                    newly_rotted += 1

            return newly_rotted

        # ==========================================
        # LAYER 3: RIPPLE MINUTE BY MINUTE
        # ==========================================
        minutes = 0

        while queue and fresh_count > 0:
            minutes += 1

            for _ in range(len(queue)):
                r, c = queue.popleft()
                fresh_count -= rot_neighbors(r, c)

        # ==========================================
        # LAYER 4: FINAL RESULT
        # ==========================================
        if fresh_count == 0:
            return minutes
        return -1
