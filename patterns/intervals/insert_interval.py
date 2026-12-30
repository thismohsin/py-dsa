
# ================================================================================
# LC 57 — Insert Interval
#
# Absorbing:           [3-------5] [6---7] [8-------10]
#                         [4---------------8]
#                      └────────────┬────────────┘
#                                   ▼
# Merged Result:       [3---------------------------10]
#
# Result so far: [[1,2], [3,10]]
# ================================================================================

# def insert_interval(intervals, new_interval):
#
#     result = []
#     i      = 0
#     n      = len(intervals)
#
#     # PHASE 1: intervals ending before new start
#     while i < n and intervals[i][1] < new_interval[0]:
#         result.append(intervals[i])
#         i += 1
#
#     # PHASE 2: merge overlapping intervals
#     while i < n and intervals[i][0] <= new_interval[1]:
#         new_interval[0] = min(new_interval[0], intervals[i][0])
#         new_interval[1] = max(new_interval[1], intervals[i][1])
#         i += 1
#
#     result.append(new_interval)
#
#     # PHASE 3: remaining intervals
#     while i < n:
#         result.append(intervals[i])
#         i += 1
#
#     return result
# insert new interval
# intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]
# newInterval = [4, 8]
# [[1, 2], [3, 10], [12, 16]]

def insert(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    left = []
    right = []
    start, end = newInterval

    for curr_start, curr_end in intervals:
        # 1. Strictly before -> goes in left pile
        if curr_end < start:
            left.append([curr_start, curr_end])

        # 2. Strictly after -> goes in right pile
        elif curr_start > end:
            right.append([curr_start, curr_end])

        # 3. Overlapping -> absorb into newInterval
        else:
            start = min(start, curr_start)
            end = max(end, curr_end)

    return left + [[start, end]] + right