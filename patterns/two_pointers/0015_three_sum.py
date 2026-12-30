# 0015 · 3Sum · Medium
# https://leetcode.com/problems/3sum/
# Pattern: two_pointers

# In the 3Sum problem, the target sum is 0.

# F + L + R = 0
# F stays fixed.
# L moves right when sum is negative.
# R moves left when sum is positive.
# When sum is zero, save the triplet.
# if value not find
#     the move F and redo again

# nums = [-4, -1, -1, 0, 1, 2]
#          F    L              R
#         -4   -1   -1    0    1    2
#         -4 + (-1) + 2 = -3  -> L RIGHT

#          F         L         R
#         -4   -1   -1    0    1    2
#         -4 + (-1) + 2 = -3  -> L RIGHT

#          F              L    R
#         -4   -1   -1    0    1    2
#         -4 + 0 + 2 = -2     -> L RIGHT

#          F                   L  R
#         -4   -1   -1    0    1    2
#         -4 + 1 + 2 = -1     -> STOP
# ##### L and R have met. No triplet found with F = -4.
# Round 2: Move F to -1

#               F    L         R
#         -4   -1   -1    0    1    2
#         -1 + (-1) + 2 = 0
#         FOUND: [-1, -1, 2]

#               F         L    R
#         -4   -1   -1    0    1    2
#         -1 + 0 + 2 = 1     -> R LEFT

#               F         L  R
#         -4   -1   -1    0    1    2
#         -1 + 0 + 1 = 0

#         FOUND: [-1, 0, 1]
# ##### Round 3: Move F to the next position
#                    F    L    R
#         -4   -1   -1    0    1    2
# Continue the same process, skipping duplicate fixed values where necessary.

class Solution:
    def threeSum(self, nums):

        # Sorting allows us to use two pointers.
        nums.sort()

        result = []

        # Fix one number at a time.
        # max u go with fixed index it 3 last because inner l r need will take other 2 position
        for i in range(len(nums) - 2):

            # Skip duplicate fixed numbers.
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:

                total = nums[i] + nums[left] + nums[right]

                if total == 0:

                    # Found a valid triplet.
                    result.append([
                        nums[i],
                        nums[left],
                        nums[right]
                    ])

                    # Skip duplicate left values.
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1

                    # Skip duplicate right values.
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    # Move both pointers to search for another triplet.
                    left += 1
                    right -= 1

                elif total < 0:

                    # Sum is too small.
                    left += 1

                else:

                    # Sum is too large.
                    right -= 1

        return result


test_cases = [
    {"input": ([-1, 0, 1, 2, -1, -4],), "expected": [[-1, -1, 2], [-1, 0, 1]]},
    {"input": ([0, 0, 0],),              "expected": [[0, 0, 0]]},
    {"input": ([1, 2, -2, -1],),         "expected": []},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)
