# ========================================================================
#  INPUT: points = [[10, 16], [2, 8], [1, 6], [7, 12]]
# ========================================================================
#
#  1. SORT BY END COORDINATE (x[1])
#     Sorted: [[1, 6], [2, 8], [7, 12], [10, 16]]
#
#  2. VISUAL TIMELINE & ARROWS
#
#     X-Axis:  1    2         6    7    8         10   12        16
#
#              |----|---------|----|----|----------|----|---------|
#     [1, 6]   [==============]
#     [2, 8]        [===================]
#     [7, 12]                      [====================]
#     [10, 16]                                     [==============]
#                             ^                         ^
#                         Arrow 1                   Arrow 2
#                         (at x=6)                  (at x=12)
#                  Pops [1,6] & [2,8]        Pops [7,12] & [10,16]
#
# ------------------------------------------------------------------------
#  3. STEP-BY-STEP STATE TRANSITION
#
#     Balloon   | Condition (start > arrow_pos) | Action & New arrow_pos | Arrows
#     ----------|-------------------------------|------------------------|-------
#     [1, 6]    | (First balloon)               | Shoot at end -> 6      |   1
#     [2, 8]    | 2 > 6  (False - Hit!)         | Already popped (6)     |   1
#     [7, 12]   | 7 > 6  (True  - Miss!)        | Shoot at end -> 12     |   2
#     [10, 16]  | 10 > 12 (False - Hit!)        | Already popped (12)    |   2
#
# ========================================================================
#  OUTPUT: 2  (Minimum arrows required)
# ========================================================================
def findMinArrowShots(points: list[list[int]]) -> int:
    if not points:
        return 0

    # 1. Sort by END coordinate so we always handle the earliest-ending balloon first
    points.sort(key=lambda x: x[1])

    arrows = 1
    arrow_pos = points[0][1]  # Shoot first arrow at the right edge of the 1st balloon
    # you have shoot at first arrow, at end becuase if u pass this window u cannot shoot at this interval
    # after shooting first interval ends value [s,end] you check next interval start [start, e] gives any value
    # if there is overlap then with first shoot u took down next interval as well, if not then u shoot another arrow at next interval end value

    for start, end in points[1:]:
        # 2. If this balloon starts AFTER our last arrow, it wasn't hit
        if start > arrow_pos:
            arrows += 1
            arrow_pos = end   # Shoot a new arrow at this balloon's right edge

    return arrows
