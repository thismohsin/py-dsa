# Interval List Intersections
# Pattern: intervals
#
# Two-pointer walk: one pointer per list, advance whoever leaves first.
#
# firstList  = [[0,2], [5,10], [13,23], [24,25]]   <- Person A's shifts
# secondList = [[1,5], [8,12], [15,24], [25,26]]   <- Person B's shifts
#
# overlap start = max(A_start, B_start)   <- last person to arrive
# overlap end   = min(A_end,   B_end)     <- first person to depart
# valid overlap  if start <= end
#
# STEP-BY-STEP:
#   a=0 b=0  A=[0,2]  B=[1,5]   overlap=[max(0,1), min(2,5)]=[1,2]   A ends first -> a++
#   a=1 b=0  A=[5,10] B=[1,5]   overlap=[max(5,1), min(10,5)]=[5,5]  B ends first -> b++
#   a=1 b=1  A=[5,10] B=[8,12]  overlap=[max(5,8), min(10,12)]=[8,10] A ends first -> a++
#   a=2 b=1  A=[13,23] B=[8,12] overlap=[max(13,8),min(23,12)]=[13,12] 13>12 NO overlap -> B ends first -> b++
#   a=2 b=2  A=[13,23] B=[15,24] overlap=[15,23]  A ends first -> a++
#   a=3 b=2  A=[24,25] B=[15,24] overlap=[24,24]  B ends first -> b++
#   a=3 b=3  A=[24,25] B=[25,26] overlap=[25,25]  A ends first -> a++
#   a=4 -> done
#
# Output: [[1,2], [5,5], [8,10], [15,23], [24,24], [25,25]]

#
# #
# GOAL: Find when BOTH Person A and Person B are online at the exact same time.
#
# RULER:       0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
# Person A:   [0---2]   [5---------10]      [13-------------------------23]
# Person B:     [1-------5]   [8------12]         [15----------------------24]
#                ^^^     ^     ^^^^^^              ^^^^^^^^^^^^^^^^^^^^^
# SHARED:       [1-2]   [5]   [8---10]            [15-------------------23]
#
#
# 1) Compare A=[0,2] vs B=[1,5]:
# RULER:       0 1 2 3 4 5
# Person A:   [0---2]
# Person B:     [1-------5]
# SHARED:       [1-2]        <-- Start = max(0,1)=1 | End = min(2,5)=2
#                            <-- A ends at 2 (earlier than 5), so drop A (i++).
#                                Keep B=[1,5] because it reaches 5!


def intervalIntersection(firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
    shared_times = []
    a_idx = 0
    b_idx = 0

    # Keep checking as long as BOTH people still have shifts left
    while a_idx < len(firstList) and b_idx < len(secondList):
        personA_start, personA_end = firstList[a_idx]
        personB_start, personB_end = secondList[b_idx]

        # 1. Both must be present before the meeting can start
        last_person_to_arrive = max(personA_start, personB_start)

        # 2. Meeting ends the moment someone leaves
        first_person_to_depart = min(personA_end, personB_end)

        # 3. Did the last person arrive BEFORE (or right as) the first person departed?
        if last_person_to_arrive <= first_person_to_depart:
            shared_times.append([last_person_to_arrive, first_person_to_depart])

        # 4. Drop whoever leaves first; keep the person who stays longer
        if personA_end < personB_end:
            a_idx += 1
        else:
            b_idx += 1

    return shared_times


if __name__ == "__main__":
    cases = [
        (
            [[0, 2], [5, 10], [13, 23], [24, 25]],
            [[1, 5], [8, 12], [15, 24], [25, 26]],
            [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]],
        ),
        (
            [[0, 10]],
            [[5, 7]],
            [[5, 7]],
        ),
        (
            [[0, 2], [4, 6]],
            [[3, 5], [7, 9]],
            [[4, 5]],
        ),
        (
            [[1, 3]],
            [[4, 6]],
            [],
        ),
    ]
    for a, b, expected in cases:
        result = intervalIntersection(a, b)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}  {result}  expected={expected}")
