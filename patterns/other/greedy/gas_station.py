# ================================================================================
#  GAS STATION (LC #134) — COMPLETE ONE-VIEW STUDY SHEET
# ================================================================================
#
#  1. QUESTION, INPUT & OUTPUT
#  -------------------------------------------------------------------------------
#  Goal:   Pick ONE starting station (with 0 initial gas) so you can drive one
#          full clockwise loop without your tank ever dropping below 0.
#
#  Input:  gas  = [3, 1, 2, 6]   (Fuel gained at each station)
#          cost = [4, 2, 1, 5]   (Fuel needed to reach the NEXT station)
#  Output: 2                     (Start at Station 2 -> completes full circle)
#
# --------------------------------------------------------------------------------
#  2. CIRCULAR TRACK DIAGRAM (Fixed Order: 0 -> 1 -> 2 -> 3 -> 0)
#  -------------------------------------------------------------------------------
#
#                     [Station 0]
#                   +3 gas / -4 cost
#                    /            \
#            (-5 cost)            (-4 cost)
#                  /                \
#          [Station 3]            [Station 1]
#        +6 gas / -5 cost       +1 gas / -2 cost
#                  \                /
#            (-1 cost)            (-2 cost)
#                    \            /
#                     [Station 2]  <-- VALID START!
#                   +2 gas / -1 cost
#
# --------------------------------------------------------------------------------
#  3. TWO-RULE INTUITION
#  -------------------------------------------------------------------------------
#  Rule 1 (Total Fuel Check):
#    If sum(gas) < sum(cost), the whole circle is impossible -> return -1.
#    (Here: sum(gas) = 12, sum(cost) = 12 -> Possible!)
#
#  Rule 2 (Greedy Reset on Empty Tank):
#    If starting at `start` makes `tank < 0` at station `i`, then `start` AND
#    every station between `start` and `i` will fail. Scrap the attempt, reset
#    `tank = 0`, and retry starting fresh at `start = i + 1`.
#
# --------------------------------------------------------------------------------
#  4. CLEAN PYTHON CODE
#  -------------------------------------------------------------------------------
 def canCompleteCircuit(gas: list[int], cost: list[int]) -> int:
     if sum(gas) < sum(cost):       # Rule 1: Not enough total gas for 1 lap
         return -1

     tank = 0
     start = 0

     for i in range(len(gas)):
         tank += gas[i] - cost[i]   # Fill up at station i, drive to i + 1

         if tank < 0:               # Rule 2: Stranded! Scrap attempt & retry
             start = i + 1          # Next candidate starting station
             tank = 0               # Reset tank to empty

     return start
#
# --------------------------------------------------------------------------------
#  5. ASCII TRACE & STATE TRANSITION
#  -------------------------------------------------------------------------------
#  Net per station (gas[i] - cost[i]):  [ -1,  -1,  +1,  +1 ]
#
#  Step (i) | gas - cost | tank Before | tank After | tank < 0? | Action / start
#  ---------|------------|-------------|------------|-----------|-----------------
#     0     |  3 - 4 = -1|      0      |     -1     | YES (Fail)| Reset! start = 1
#     1     |  1 - 2 = -1|      0      |     -1     | YES (Fail)| Reset! start = 2
#     2     |  2 - 1 = +1|      0      |     +1     | NO  (OK)  | Keep start = 2
#     3     |  6 - 5 = +1|     +1      |     +2     | NO  (OK)  | Keep start = 2
#
#  Verify full circle from start = 2:
#    Stn 2 (+1 -> tank=1) -> Stn 3 (+1 -> tank=2) -> Stn 0 (-1 -> tank=1) -> Stn 1 (-1 -> tank=0) -> Done!
#
# ================================================================================



#      We don't need to restart the loop because total fuel across the entire circle is checked first (sum(gas) >= sum(cost)). Whatever fuel debt exists in the failed first half is mathematically guaranteed to be covered by the surplus fuel accumulated in the second half.
#  total circle = RED SEGMENT   + GREEN SEGMENT >=0
#      ================================================================================
#       INPUT:  gas  = [3, 4, 1, 5, 4]    (Total Gas  = 17)
#               cost = [2, 3, 6, 3, 3]    (Total Cost = 17  --> Total Net = 0 >= 0)
#      ================================================================================
#
#       Net per station (gas[i] - cost[i]):
#
#         Station:      0       1       2       3       4
#         Net diff:    +1      +1      -5      +2      +1
#                     \_______________/       \_________/
#                       RED SEGMENT             GREEN SEGMENT
#                    (+1 +1 -5 = -3 debt)     (+2 +1 = +3 surplus)
#
#      --------------------------------------------------------------------------------
#       STEP-BY-STEP TRACE (Why we don't loop back after index 4)
#      --------------------------------------------------------------------------------
#
#       1. Start at 0 (tank = 0):
#          - i = 0: tank = 0 + 1 = +1  (Succeeds! Moves to Stn 1)
#          - i = 1: tank = 1 + 1 = +2  (Succeeds! Moves to Stn 2)
#          - i = 2: tank = 2 - 5 = -3  (CRASH! tank < 0)
#
#          * Why skip Stn 1 and Stn 2?
#            - Starting at 0 gave us +2 extra fuel at Stn 2 and we STILL crashed (-3).
#            - Starting fresh at Stn 1 (with 0 fuel) gives -4 at Stn 2 -> crashes!
#            - Starting fresh at Stn 2 (with 0 fuel) gives -5 at Stn 2 -> crashes!
#            -> So Stations 0, 1, and 2 are ALL proven dead. Reset start = 3, tank = 0!
#
#       2. Resume from start = 3 (tank = 0):
#          - i = 3: tank = 0 + 2 = +2  (Succeeds! Moves to Stn 4)
#          - i = 4: tank = 2 + 1 = +3  (Succeeds! Reaches end of array with +3 surplus)
#
#       3. Why don't we simulate wrapping around 4 -> 0 -> 1 -> 2 -> 3?
#          - Look at the tank at the end of index 4: tank = +3.
#          - Look at the entire skipped Red Segment (0 -> 1 -> 2): +1 + 1 - 5 = -3.
#          - When you drive into the Red Segment with +3 in your tank:
#              Stn 0: 3 + 1 = 4
#              Stn 1: 4 + 1 = 5
#              Stn 2: 5 - 5 = 0  --> Arrives back at Stn 3 with 0 fuel!
#
#      ================================================================================
#       OUTPUT: 3
#      ================================================================================
