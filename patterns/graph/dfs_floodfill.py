class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        rows = len(image)
        cols = len(image[0])
        old_color = image[sr][sc]

        # Edge Case: If starting pixel is ALREADY the target color, do nothing!
        # (Prevents infinite back-and-forth loops)
        if old_color == color:
            return image


#     BEFORE (`image`):          AFTER (`image`):
#     [ 1, 1 ]                   [ 2, 2 ]
#     [ 1, 0 ]                   [ 2, 0 ]   <-- (1,1) stays 0 (not old_color)
#
#
#     CALL TREE (Start at 0, 0):
#
#                        dfs(0, 0)  [Paints 1 -> 2]
#                      /     |      \        \
#                    up     down    left     right
#                    /       |        \        \
#               (-1,0)     (1,0)      (0,-1)   (0,1)
#               Bounds   [Paints 2]   Bounds   [Paints 2]
#
#                 |      /  |  \  \     |      /  |  \  \
#                       u   d   l  r          u   d   l  r
#
#                       |   |   |  |          |   |   |  |
#                    (0,0)(2,0)(1,-1)(1,1) (-1,1)(1,1)(0,0)(0,2)
#                    Is 2  Bnd  Bnd  Is 0   Bnd  Is 0 Is 2  Bnd
#                    Stop  Stop Stop Stop   Stop Stop Stop  Stop

        def dfs(r: int, c: int) -> None:
            # 1. STOP CONDITION: Out of bounds OR not matching old_color
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return
            if image[r][c] != old_color:
                return

            # 2. PAINT CURRENT PIXEL (This also marks it as 'visited'!)
            image[r][c] = color

            # 3. SPREAD TO 4 NEIGHBORS
            dfs(r - 1, c)   # Up
            dfs(r + 1, c)   # Down
            dfs(r, c - 1)   # Left
            dfs(r, c + 1)   # Right

        dfs(sr, sc)
        return image


