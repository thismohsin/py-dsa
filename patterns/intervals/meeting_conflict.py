def canAttendMeetings(intervals: list[list[int]]) -> bool:
    # Sort meetings chronologically by start time
    intervals.sort(key=lambda meeting: meeting[0])

    for i in range(1, len(intervals)):
        prev_meeting = intervals[i - 1]
        curr_meeting = intervals[i]

        prev_end = prev_meeting[1]
        curr_start = curr_meeting[0]

        # Conflict: the previous meeting runs past the start of the current one
        if prev_end > curr_start:
            return False

    return True
