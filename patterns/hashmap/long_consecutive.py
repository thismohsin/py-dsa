# ========================================================================
#  INPUT:  nums = [100, 4, 200, 1, 3, 2]
# ========================================================================
#
#  1. PLACE ON NUMBER LINE (`num_set = {1, 2, 3, 4, 100, 200}`)
#
#     [1]──[2]──[3]──[4]              [100]              [200]
#      ^                                ^                  ^
#    Start!                           Start!             Start!
#  (0 not in set)                  (99 not in set)    (199 not in set)
#
# ------------------------------------------------------------------------
#  2. CHECK EACH NUMBER IN `num_set`
#
#     num | Condition: `num - 1 not in set` | Action & Walk         | length | longest
#     ----|---------------------------------|-----------------------|--------|--------
#      1  | True  (0 not in set -> START!)  | Walk: 1 -> 2 -> 3 -> 4|   4    |    4
#      2  | False (1 is in set -> Skip)     | —                     |   —    |    4
#      3  | False (2 is in set -> Skip)     | —                     |   —    |    4
#      4  | False (3 is in set -> Skip)     | —                     |   —    |    4
#     100 | True  (99 not in set -> START!) | Walk: 100 (stops)     |   1    |    4
#     200 | True  (199 not in set -> START!)| Walk: 200 (stops)     |   1    |    4
#
# ========================================================================
#  OUTPUT: 4  (Longest sequence: 1 -> 2 -> 3 -> 4)
# ========================================================================

def longest_consecutive(nums: list[int]) -> int:
    num_set = set(nums)      # O(1) lookup & removes duplicates
    longest = 0

    for num in num_set:
        # 1. Only start counting if `num` is the START of a sequence
        if num - 1 not in num_set:
            curr = num
            length = 1

            # 2. Walk forward as long as the next consecutive number exists
            while curr + 1 in num_set:
                curr += 1
                length += 1

            longest = max(longest, length)

    return longest
