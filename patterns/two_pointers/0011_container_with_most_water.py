# 0011 · Container With Most Water · Medium
# https://leetcode.com/problems/container-with-most-water/
# Pattern: two_pointers

#   |               |   <-- Right plank is taller (height 7)
#   |               |
#   |   |           |   <-- Left plank is shorter (height 4)
#   |   |   |       |
# --+---+---+---+---+--
#   L               R

# Tiny Example: height = [2, 8, 3]
#
#       |          (height 8 at index 1)
#       |
#       |
#       |
#       |
#
#       |   |      (height 3 at index 2)
#   |   |   |      (height 2 at index 0)
# --+---+---+--
#   0   1   2
#
# You have 3 possible buckets you could build by picking two lines:
# 1. Pick index 0 and 1 (heights 2 and 8):
#     • Distance between them (Width) = 1 - 0 = 1
#     • Water spills over the shorter wall (Height) = 2
#     • Water = 1 × 2 = 2
# 2. Pick index 1 and 2 (heights 8 and 3):
#     • Distance between them (Width) = 2 - 1 = 1
#     • Water spills over the shorter wall (Height) = 3
#     • Water = 1 × 3 = 3
# 3. Pick index 0 and 2 (heights 2 and 3): (Index 1 in the middle is ignored!)
#     • Distance between them (Width) = 2 - 0 = 2
#     • Water spills over the shorter wall (Height) = 2
#     • Water = 2 × 2 = 4  <-- Winner!

class Solution:
    def maxArea(self, height: list[int]) -> int:
        # 1. Start at the two outermost walls (maximum width)
        left = 0
        right = len(height) - 1
        max_water = 0

        # 2. Move inward until the two pointers meet
        while left < right:
            # Width is the distance between the two walls
            width = right - left

            # Water spills over the shorter wall
            water_height = min(height[left], height[right])

            # Calculate current water and save the highest record
            current_water = width * water_height
            max_water = max(max_water, current_water)

            # 3. Throw away the shorter wall and move inward to look for a taller one
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_water


test_cases = [
    {"input": ([2, 8, 3],),              "expected": 4},
    {"input": ([1, 8, 6, 2, 5, 4, 8, 3, 7],), "expected": 49},
    {"input": ([1, 1],),                 "expected": 1},
    {"input": ([4, 3, 2, 1, 4],),        "expected": 16},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
