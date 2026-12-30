# ==============================================================================
# Maximum Number of Overlapping Meetings (Meeting Rooms II - LC #253)
# ==============================================================================
# Input: meetings = [[1, 5], [2, 6], [4, 7]]
#
# Time:  1   2   3   4   5   6   7
# A:     [---------------]           (1, +1)  (5, -1)
# B:         [---------------]       (2, +1)  (6, -1)
# C:                 [-----------]   (4, +1)  (7, -1)
#
# Rule 1: Split every [start, end] into (start, +1) and (end, -1)
# Rule 2: Sort events by (time, delta) -> events.sort()
#         * Why? If time ties (e.g., 5), -1 (end) runs BEFORE +1 (start)
#         * Wrong: meetings.sort(key=lambda x: x[0]) (only sorts intervals, not events)
#
# Sorted Events & State Transition:
# TIME   EVENT    ACTIVE    MAX    MEANING
# ------------------------------------------------------------------
#  1      +1        1        1     A starts
#  2      +1        2        2     B starts
#  4      +1        3        3     C starts  <-- Peak overlap = 3
#  5      -1        2        3     A ends
#  6      -1        1        3     B ends
#  7      -1        0        3     C ends
#
# Output: max_active = 3
# ==============================================================================


def minMeetingRooms(meetings: list[list[int]]) -> int:
    events = []
    for start, end in meetings:
        events.append((start, +1))   # +1 room needed
        events.append((end, -1))     # -1 room freed

    events.sort()

    rooms_in_use = 0                 # Was: active
    max_rooms_needed = 0             # Was: max_active

    for time, room_change in events: # Was: delta
        rooms_in_use += room_change
        max_rooms_needed = max(max_rooms_needed, rooms_in_use)

    return max_rooms_needed

# intervals = [[0, 30], [5, 10], [15, 20]]
# start_times: [  0,   5,  15 ]
#                 ^
#              start_idx
# end_times:   [ 10,  20,  30 ]
#                 ^
#              end_idx
# Step | curr_start vs earliest_end | Action     | Rooms In Use | Max Rooms
# -----+----------------------------+------------+--------------+----------
#   1  |     0      <      10       | start++    |   0 -> 1     |     1
#   2  |     5      <      10       | start++    |   1 -> 2     |     2
#   3  |    15      >=     10       | end++      |   2 -> 1     |     2
#   4  |    15      <      20       | start++    |   1 -> 2     |     2
# -----+----------------------------+------------+--------------+----------
# Done (start_idx == 3) -> Return 2


def minMeetingRooms_with_two_ptr(intervals: list[list[int]]) -> int:
    if not intervals:
        return 0

    # Separate all start times and end times, and sort both chronologically
    start_times = sorted(meeting[0] for meeting in intervals)
    end_times = sorted(meeting[1] for meeting in intervals)

    rooms_in_use = 0
    max_rooms_needed = 0

    start_idx = 0
    end_idx = 0

    # Walk through every meeting arrival in chronological order
    while start_idx < len(intervals):
        curr_start = start_times[start_idx]
        earliest_end = end_times[end_idx]

        # A meeting starts BEFORE the earliest ongoing meeting finishes -> need a new room
        if curr_start < earliest_end:
            rooms_in_use += 1
            max_rooms_needed = max(max_rooms_needed, rooms_in_use)
            start_idx += 1
        # A meeting finished at or before curr_start -> free up that room!
        else:
            rooms_in_use -= 1
            end_idx += 1

    return max_rooms_needed


# ============================================================
# 6. LC #253 — MEETING ROOMS II
# ============================================================
#
# INPUT:  intervals = [[0,30],[5,10],[15,20]]
# OUTPUT: 2
#
# INTUITION:
# Min-heap of end times tracks rooms in use.
# Sort by start. For each meeting: if the earliest-ending room
# is free (heap top <= current start), reuse it (pop and push).
# Otherwise open a new room (just push).
# Heap size at end = number of rooms needed.
#
# STAGING:
#
#  sorted: [[0,30],[5,10],[15,20]]
#  heap=[]
#
#  [0,30]:  heap empty → push 30     heap=[30]  rooms=1
#  [5,10]:  heap top=30 > 5 → new    push 10    heap=[10,30]  rooms=2
#  [15,20]: heap top=10 <= 15 → reuse pop 10, push 20  heap=[20,30]  rooms=2
#  answer=2 (heap size)
#
# ============================================================

def min_meeting_rooms_with_heap(intervals):

    intervals.sort(key=lambda x: x[0])
    heap = []   # min-heap of end times

    for start, end in intervals:

        if heap and heap[0] <= start:
            heapq.heapreplace(heap, end)   # reuse earliest-ending room
        else:
            heapq.heappush(heap, end)      # open new room

    return len(heap)
