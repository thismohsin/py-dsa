# ==============================================================================
# [LC 560] SUBARRAY SUM EQUALS K — COMPLETE CONCEPT & CODE NOTES
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. WHY (current_sum - previous_sum = k) AND NOT (current + previous = k)?
# ------------------------------------------------------------------------------
# A subarray is a contiguous slice created by CHOPPING OFF an unwanted prefix
# from the current prefix sum.
#
#        PREVIOUS PREFIX          DESIRED SUBARRAY
#        +----------------+      +----------------+
# Array  |  unwanted      |      |  wanted (= k)  |
#        +----------------+      +----------------+
#        <---------------------------------------->
#                   CURRENT PREFIX SUM
#
#        CURRENT PREFIX SUM
#      - PREVIOUS PREFIX SUM
#      -----------------------
#        DESIRED SUBARRAY SUM (k)
#
# Rearranging the algebra gives our lookup formula:
#        current_sum - previous_sum = k   ===>   previous_sum = current_sum - k


# ------------------------------------------------------------------------------
# 2. CONCRETE EXAMPLE TRACE: nums =, k = 3
# ------------------------------------------------------------------------------
# Index:         (init)     0          1          2
# Numbers:                 [1]        [2]        [3]
# current_sum:      0 ----> 1 -------> 3 -------> 6
#
# At Index 2 (current_sum = 6, target k = 3):
#   Remove unwanted prefix [1] (sum = 1):   6 - 1 = 5  (Remaining:, sum = 5)
#   Remove unwanted prefix [1, 2] (sum = 3): 6 - 3 = 3  (Remaining:,    sum = 3 == k!)
#
# Full Lookup Table for nums =, k = 3:
#   idx          :  init     0      1      2
#   num          :   -      [1]    [2]    [3]
#   current_sum  :   0       1      3      6
#   needed (S-3) :   -      -2      0      3
#   in seen?     :   -      NO    YES(1) YES(1)
#   subarray     :   -       -    [1, 2]  [3]
#   count        :   0       0      1      2      --> Final Answer: 2


# ------------------------------------------------------------------------------
# 3. VERSION A: SET ONLY (WHY IT FAILS ON NEGATIVE NUMBERS / ZEROS)
# ------------------------------------------------------------------------------
# Bug: A set only tracks IF a prefix sum appeared, NOT HOW MANY TIMES.
# On nums = [1, -1, 0], k = 0:
#   Prefix sums are: 0 (init) -> 1 -> 0 -> 0
#   Because 0 appears 3 times, there are 3 valid subarrays: [1, -1], [0], [1, -1, 0].
#   A set collapses duplicate 0s and undercounts (returns 2 instead of 3).

def subarray_sum_set_buggy(nums: list[int], k: int) -> int:
    seen = {0}
    current_sum = 0
    count = 0

    for num in nums:
        current_sum += num
        needed = current_sum - k

        if needed in seen:
            count += 1  # BUG: only adds 1 even if `needed` occurred multiple times

        seen.add(current_sum)

    return count

# ==============================================================================
# [LC 560] SUBARRAY SUM EQUALS K — CLEAN ASCII TRANSITION TRACE
# ==============================================================================
# INPUT  : nums = [3, 4, 7, -2, 2],  k = 7
# OUTPUT : 3   (Subarrays:, [7], [7, -2, 2])
# RULE   : needed = prefix_curr_sum - k   (Check map FIRST -> Update map SECOND)
# ==============================================================================
#
#   STEP | NUM | PREFIX_SUM | NEEDED (S-7) | IN SEEN? | COUNT | SEEN MAP AFTER STEP
#   -----+-----+------------+--------------+----------+-------+-------------------------
#   init |  -  |     0      |      -       |    -     |   0   | {0: 1}
#     0  |  3  |     3      |  3 - 7 = -4  |   NO     |   0   | {0: 1, 3: 1}
#     1  |  4  |     7      |  7 - 7 =  0  |  YES (1) |   1   | {0: 1, 3: 1, 7: 1}
#     2  |  7  |    14      | 14 - 7 =  7  |  YES (1) |   2   | {0: 1, 3: 1, 7: 1, 14: 1}
#     3  | -2  |    12      | 12 - 7 =  5  |   NO     |   2   | {0: 1, 3: 1, 7: 1, 14: 1, 12: 1}
#     4  |  2  |    14      | 14 - 7 =  7  |  YES (1) |   3   | {0: 1, 3: 1, 7: 1, 14: 2, 12: 1}
#
# ==============================================================================
# RULER TRANSITION (WHY STEP 4 FINDS [7, -2, 2]):
#
#   Prefix Sum:   0 -----> 3 -----> 7 -----> 14 -----> 12 -----> 14
#                                   ^                             ^
#                             seen[7] = 1                  prefix_curr_sum = 14
#                                   |                             |
#                                   +------- [7, -2, 2] ----------+
#                                        14 - 7 = 7 (sum == k)
# ==============================================================================

# ------------------------------------------------------------------------------
# 4. VERSION B: HASH MAP WITH FREQUENCIES (OPTIMAL LC 560 SOLUTION)
# ------------------------------------------------------------------------------
# Fix: Map {prefix_sum: frequency} so duplicate prefix sums are counted accurately.
# Time: O(n) | Space: O(n)

def subarray_sum(nums: list[int], k: int) -> int:
    prefix_curr_sum = 0
    count = 0

    # Base case: prefix sum 0 has been seen 1 time before index 0
    seen = {0: 1}

    for i in range(len(nums)):
        # 1. Update running prefix sum
        prefix_curr_sum = prefix_curr_sum + nums[i]

        # 2. Calculate required past prefix sum to chop off
        needed = prefix_curr_sum - k

        # 3. If that past prefix sum exists, add how many times it appeared
        if needed in seen:
            count = count + seen[needed]

        # 4. Record current prefix sum frequency in the map
        if prefix_curr_sum in seen:
            seen[prefix_curr_sum] = seen[prefix_curr_sum] + 1
        else:
            seen[prefix_curr_sum] = 1

    return count


# ------------------------------------------------------------------------------
# 5. VERSION C: SLIDING WINDOW (ONLY FOR STRICTLY POSITIVE NUMBERS)
# ------------------------------------------------------------------------------
# Why it fails with negatives/zeros: Shrinking from `left` assumes sum decreases,
# which breaks when negative numbers exist. Also misses zero-sum extensions.
#[3, 4, -2]  k=5
#o/p=true with 3 4 -2 >>> (3 + 4 - 2 = 5).
# window = [3]        (sum = 3 < 5) -> keep expanding
# window = [3, 4]     (sum = 7 > 5) -> TOO BIG!
# window = [4 -2]     (sum = 2 < 5) -> keep expanding
# your missed recoding 3 4 2 since your logic is around increasing and decreasing
# which genrally works in increasing monotonic array.
def subarray_sum_sliding_window_positives_only(nums: list[int], k: int) -> int:
    left = 0
    current_sum = 0
    count = 0

    for right in range(len(nums)):
        current_sum = current_sum + nums[right]

        while left <= right and current_sum > k:
            current_sum = current_sum - nums[left]
            left = left + 1

        if current_sum == k:
            count = count + 1

    return count


# ------------------------------------------------------------------------------
# 6. VERSION D: RETURN SUBARRAY INDICES (STORE FIRST INDEX INSTEAD OF COUNT)
# ------------------------------------------------------------------------------
# Variation: Store {prefix_sum: earliest_index} to return (left, right) bounds.
# Base case: {0: -1} because if `needed == 0`, subarray starts at (-1 + 1) = 0.

def find_subarray_indices(nums: list[int], k: int) -> tuple[int, int] | None:
    current_sum = 0
    seen = {0: -1}

    for i in range(len(nums)):
        current_sum = current_sum + nums[i]
        needed = current_sum - k

        if needed in seen:
            left = seen[needed] + 1   # Subarray starts right after `needed` ended
            right = i                 # Subarray ends at current index `i`
            return (left, right)

        # Only store the FIRST occurrence so subarrays stay as long as possible
        if current_sum not in seen:
            seen[current_sum] = i

    return None



#
# ================================================================================
# GOAL: Count subarrays summing to k = 7 in nums = [3, 4, 7, -2, 2]
# FORMULA: current_sum - old_sum = k   --->   Look for (current_sum - 7) in map
# ================================================================================
#
# INDEX:          (start)      0          1          2          3          4
# ARRAY (nums):               [3]        [4]        [7]       [-2]        [2]
#
#                              |          |          |          |          |
# RUNNING SUM:       0 ------> 3 -------> 7 -------> 14 ------> 12 ------> 14
#                    ^         ^          ^          ^          ^          ^
#
#                    |         |          |          |          |          |
#            +-------+         |          |          |          |          |
#
#            |                 |          |          |          |          |
#            v                 v          v          v          v          v
# ================================================================================
# STEP-BY-STEP EXECUTION & MAP STATE
# ================================================================================
#
# [INIT]   current_sum = 0
#          MAP: { 0: 1 }                       (0 seen once before array starts)
#          COUNT: 0
# --------------------------------------------------------------------------------
# [i = 0]  num = 3  -->  current_sum = 3
#          ASK MAP: Was (3 - 7 = -4) seen?     --> NO
#          UPDATE MAP: { 0: 1, 3: 1 }
#          COUNT: 0
# --------------------------------------------------------------------------------
# [i = 1]  num = 4  -->  current_sum = 7
#          ASK MAP: Was (7 - 7 = 0) seen?      --> YES (1 time, at INIT)
#                   Subarray found: [3, 4]     (from after INIT to i=1)
#          UPDATE MAP: { 0: 1, 3: 1, 7: 1 }
#          COUNT: 1
# --------------------------------------------------------------------------------
# [i = 2]  num = 7  -->  current_sum = 14
#          ASK MAP: Was (14 - 7 = 7) seen?     --> YES (1 time, at i=1)
#                   Subarray found: [7]        (from after i=1 to i=2)
#          UPDATE MAP: { 0: 1, 3: 1, 7: 1, 14: 1 }
#          COUNT: 2
# --------------------------------------------------------------------------------
# [i = 3]  num = -2 -->  current_sum = 12
#          ASK MAP: Was (12 - 7 = 5) seen?     --> NO
#          UPDATE MAP: { 0: 1, 3: 1, 7: 1, 14: 1, 12: 1 }
#          COUNT: 2
# --------------------------------------------------------------------------------
# [i = 4]  num = 2  -->  current_sum = 14
#          ASK MAP: Was (14 - 7 = 7) seen?     --> YES (1 time, at i=1)
#                   Subarray found: [7, -2, 2] (from after i=1 to i=4)
#          UPDATE MAP: { 0: 1, 3: 1, 7: 1, 14: 2, 12: 1 }  <-- 14 now seen TWICE!
#          COUNT: 3
# ================================================================================
# FINAL ANSWER: 3 subarrays  -->, [7], and [7, -2, 2]
# ================================================================================
# def lookup_sum_equal_k():

def subarray_sum(nums: list[int], k: int) -> int:
    # [INIT] Store {prefix_sum: how_many_times_seen}
    # {0: 1} represents running sum 0 seen once before the array starts
    seen = {0: 1}
    current_sum = 0
    count = 0

    for num in nums:
        # 1. Update running sum
        current_sum += num

        # 2. ASK MAP: Was (current_sum - k) seen earlier?
        needed_sum = current_sum - k
        if needed_sum in seen:
            count += seen[needed_sum]

        # 3. UPDATE MAP: Record the current running sum
        seen[current_sum] = seen.get(current_sum, 0) + 1

    return count


# ------------------------------------------------------------------------------
# 7. PATTERN CHEAT SHEET
# ------------------------------------------------------------------------------
# - Many static range sum queries         -> 1D Prefix Sum Array
# - Count subarrays with sum K (any nums) -> Prefix Sum + Frequency Map {sum: count}
# - Longest subarray with sum K           -> Prefix Sum + Index Map {sum: first_idx}
# - Subarray sum K (positive nums only)   -> Sliding Window (Two Pointers)


# --- Quick Verification ---
if __name__ == "__main__":
    print(subarray_sum_set_buggy([1, -1, 0], 0))  # Output: 2 (Wrong)
    print(subarray_sum([1, -1, 0], 0))            # Output: 3 (Correct)
    print(subarray_sum([1, 2, 3], 3))             # Output: 2 ([1, 2] and)
    print(find_subarray_indices([1, 2, 3, 4], 5)) # Output: (1, 2) -> [2, 3]
