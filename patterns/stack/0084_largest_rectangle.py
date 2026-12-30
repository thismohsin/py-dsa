# 0084 · Largest Rectangle in Histogram · Hard
# https://leetcode.com/problems/largest-rectangle-in-histogram/
# Pattern: stack

# "How far can I stretch a rectangle while maintaining MY height?"
# Stretch left until the first shorter bar.
# Stretch right until the first shorter bar.
# Everything between those boundaries can support your height.

# LC 84 — Largest Rectangle
# Previous + Next Smaller
# Both directions
# Find nearest smaller bar on both sides.
# Pop greater or equal elements.
# Width = NSE - PSE - 1.
# Area = height × width.
#
# The Core Formula
# For every bar at index i:
# • Left Wall  (left[i]):  Index of the Previous Smaller Element (if none exists, use -1).
# • Right Wall (right[i]): Index of the Next Smaller Element     (if none exists, use n).
# • Width: right[i] - left[i] - 1
# • Area:  heights[i] * width
# (For heights = [2,1,5,6,2,3], max area = 10 from height 5 across indices 2 and 3: 5*2=10)

class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)

        # 1. Previous Smaller Element (Left to Right) -> stores indices
        left = [-1] * n
        stack = []
        for i in range(0, n, 1):
            curr_height = heights[i]
            while len(stack) > 0 and heights[stack[-1]] >= curr_height:
                stack.pop()
            if len(stack) > 0:
                left[i] = stack[-1]
            stack.append(i)

        # 2. Next Smaller Element (Right to Left) -> stores indices
        right = [n] * n  # Default is n (right edge of histogram)
        stack = []
        for i in range(n - 1, -1, -1):
            curr_height = heights[i]
            while len(stack) > 0 and heights[stack[-1]] >= curr_height:
                stack.pop()
            if len(stack) > 0:
                right[i] = stack[-1]
            stack.append(i)

        # 3. Calculate Max Area
        max_area = 0
        for i in range(n):
            width = right[i] - left[i] - 1
            area = heights[i] * width
            max_area = max(max_area, area)

        return max_area


test_cases = [
    {"input": ([2, 1, 5, 6, 2, 3],), "expected": 10},
    {"input": ([2, 4],),              "expected": 4},
    {"input": ([1],),                 "expected": 1},
    {"input": ([1, 1],),              "expected": 2},
    {"input": ([5, 4, 3, 2, 1],),    "expected": 9},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
