# input: candidates = (1, 1, 2, 5), target = 4
# output: [(1, 1, 2)]
# ###
# candidates  = (1, 1, 2, 5)  (sorted so duplicate numbers sit side-by-side)
# index       =  0  1  2  3
# state       = ()
# results     = []
# is_complete : remaining == 0 (SAVE!)
# pruning     : 1) cand > remaining -> BREAK!
#               2) i > start_index and cand[i] == cand[i - 1] -> CONTINUE! (blocks duplicate branch)
# ###

# =========================================================================================================================================================================
# 1. EXTRA-WIDE CALL-STACK TREE: choices = (1, 1, 2, 5), target = 4
#    index:                                 0  1  2  3
#    • Every [L#] box shows: 1) Exact backtrack(start, state, rem) call
#                            2) Available choices[start:] slice for that node's for-loop
# =========================================================================================================================================================================
#
#                                                                          [L0: ROOT CALL]
#                                                                backtrack(start=0, state=(), rem=4)
#                                                                available choices[0:] = (1, 1, 2, 5)
#                                        _______________________________/         |         |        \_______________________________
#                                       /                                         |         |                                        \
#   ① i=0: picked choices[0] = 1 ▼     /          ⑩ loop i=1: choices[1] = 1      |         | ⑪ i=2: picked choices[2] = 2 ▼          \ ⑬ loop i=3: choices[3] = 5
#     (1 <= 4) -> state=(1), rem=3    /           i=1 > start=0 & 1 == 1          |         |   (2 <= 4) -> state=(2), rem=2           \ 5 > rem=4!
#     ⑨ pop(1) ▲                     /            [DUPE -> CONTINUE!]             |         |   ⑫ pop(2) ▲                              \ [REJECT & BREAK]
#                                   v                                             X         v                                            X
#     +---------------------------------------------------------------+                 +-------------------------------+
#     |                        [L1: start=1]                          |                 |         [L1: start=3]         |
#     |              backtrack(start=1, state=(1), rem=3)             |                 |backtrack(start=3,state=(2),rem=2)|
#     |              available choices[1:] = (1, 2, 5)                |                 |available choices[3:] = (5)    |
#     +---------------------------------------------------------------+                 +-------------------------------+
#               /                                 |                \                                    |
#   ② i=1: picked choices[1] = 1 ▼    ⑦ i=2: picked choices[2] = 2 ▼ loop i=3:                          loop i=3:
#     (i==start=1: ALLOWED!)            (2 <= 3) -> state=(1,2),    choices[3] = 5                      choices[3] = 5
#     state=(1,1), rem=2                  rem=1                     try +5 -> (1,5)?                    try +5 -> (2,5)?
#     ⑥ pop(1) ▲                        ⑧ pop(2) ▲                  5 > rem=3!                          5 > rem=2!
#              |                                 |                  [REJECT & BREAK]                    [REJECT & BREAK]
#              v                                 v                                                      (pops 2 ▲)
#     +---------------------------------+ +---------------------------------+
#     |          [L2: start=2]          | |          [L2: start=3]          |
#     |backtrack(start=2,state=(1,1),rem=2)|backtrack(start=3,state=(1,2),rem=1)|
#     |available choices[2:] = (2, 5)   | |available choices[3:] = (5)      |
#     +---------------------------------+ +---------------------------------+
#              |                                          |
#   ③ i=2: picked choices[2] = 2 ▼                   loop i=3:
#     (2 <= 2) -> state=(1,1,2), rem=0               choices[3] = 5
#     ⑤ pop(2) ▲                                     try +5 -> (1,2,5)?
#              |                                     5 > rem=1!
#              v                                     [REJECT & BREAK]
#     +---------------------------------+            (pops 2 ▲)
#     |        [L3: BASE CASE]          |
#     |backtrack(start=3,state=(1,1,2),rem=0)|
#     |available choices[3:] = (5)      |
#     +---------------------------------+
#              |
#     ④ rem == 0! res.append((1, 1, 2))
#       (returns up ▲ without looping)


# ===========================================================================================================================================================
# 2. VERTICAL EXECUTION TRACE
# ===========================================================================================================================================================
#
# START: state = (), results = [], start_index = 0, rem = 4
# │
# ├── 1. CHOOSE 1 (i=0: 1 <= 4) ──► state = (1), passes start_index = 1, rem = 3
# │   │
# │   ├── 2. CHOOSE 1 (i=1: i == start_index, so 2nd '1' IS allowed!) ──► state = (1, 1), passes start = 2, rem = 2
# │   │   │
# │   │   ├── 3. CHOOSE 2 (i=2: 2 <= 2) ──► state = (1, 1, 2), passes start = 3, rem = 0
# │   │   │   └── BASE CASE HIT (rem == 0): results.append((1, 1, 2)) ──► results = [(1, 1, 2)]
# │   │   │   ◄── UNCHOOSE (pop 2) ──► state = (1, 1), rem = 2
# │   │   │
# │   │   └── loop i=3: try +5 (1, 1, 5)? ──► 5 > rem=2! [REJECT & BREAK]
# │   │   ◄── UNCHOOSE (pop 1) ──► state = (1), rem = 3
# │   │
# │   ├── 2. CHOOSE 2 (i=2: 2 <= 3) ──► state = (1, 2), passes start = 3, rem = 1
# │   │   └── loop i=3: try +5 (1, 2, 5)? ──► 5 > rem=1! [REJECT & BREAK]
# │   │   ◄── UNCHOOSE (pop 2) ──► state = (1), rem = 3
# │   │
# │   └── loop i=3: try +5 (1, 5)? ──► 5 > rem=3! [REJECT & BREAK]
# │
# ├── ◄── UNCHOOSE (pop 1) ──► state = (), rem = 4  (Clean slate!)
# │
# ├── loop i=1: try +1 ──► i=1 > start_index=0 AND cand[1]==cand[0] (1 == 1) ──► [DUPE -> CONTINUE!] (skips duplicate tree!)
# │
# ├── 1. CHOOSE 2 (i=2: 2 <= 4) ──► state = (2), passes start = 3, rem = 2
# │   └── loop i=3: try +5 (2, 5)? ──► 5 > rem=2! [REJECT & BREAK]
# │
# ├── ◄── UNCHOOSE (pop 2) ──► state = (), rem = 4
# │
# └── loop i=3: try +5 ──► 5 > rem=4! [REJECT & BREAK]
#
# END: return results ──► [(1, 1, 2)]

# ===========================================================================================================================================================
# 3. STATE VISITS & FOR-LOOP TRACE
# ===========================================================================================================================================================
#
# state visits       : () -> (1) -> (1, 1) -> (1, 1, 2) [rem==0 SAVE!] -> (1, 1) -> (1)
#                                -> (1, 2) [try +5? 5>1 BREAK!] -> (1) -> ()
#                         -> [i=1: DUPE 1 SKIPPED!]
#                         -> (2) [try +5? 5>2 BREAK!] -> ()
#                         -> [i=3: try +5? 5>4 BREAK!]
#
# result condition   : rem == 0  --> captures (1, 1, 2)
#
# start              : state = (), rem = 4
# for loop (passes i + 1 so each index is used once; skips i > start_index when cand[i] == cand[i-1]):
#     i=0 (1) explores (1, 2, 5)  -->  state: () -> (1) -> (1, 1) -> (1, 1, 2)        -->  res: [(1, 1, 2)]
#                                      pop  : (1, 1, 2x) -> (1, 1) -> try +5 (1,1,5)?  (REJECT & BREAK: 5 > rem=2)
#                                      pop  : (1, 1x) -> (1)
#                                 -->  state: (1) -> (1, 2) -> try +5 (1, 2, 5)?       (REJECT & BREAK: 5 > rem=1)
#                                      pop  : (1, 2x) -> (1) -> try +5 (1, 5)?         (REJECT & BREAK: 5 > rem=3)
#                                      pop  : (1x) -> ()                               (back to empty!)
#
#     i=1 (1) skipped             -->  i=1 > start_index=0 and 1 == 1                  (DUPE -> CONTINUE!)
#     i=2 (2) explores (5)        -->  state: () -> (2) -> try +5 (2, 5)?              (REJECT & BREAK: 5 > rem=2)
#                                      pop  : (2x) -> ()                               (back to empty!)
#     i=3 (5) rejected            -->  try +5 (5)?                                     (REJECT & BREAK: 5 > rem=4)
#
# final res: [(1, 1, 2)]

def combinationSum2(candidates: list[int], target: int) -> list[list[int]]:
    candidates.sort()                                              # 1. Sort so duplicates sit next to each other
    results = []

    def backtrack(start_index: int, state: list[int], remaining: int) -> None:
        if remaining == 0:                                         # Base case: exact target reached
            results.append(state.copy())
            return

        for i in range(start_index, len(candidates)):
            if candidates[i] > remaining:                          # Prune 1: sorted array -> all later items overshoot
                break
            if i > start_index and candidates[i] == candidates[i - 1]:
                continue                                           # Prune 2: skip duplicate choice at the SAME level

            state.append(candidates[i])                            # 1. CHOOSE
            backtrack(i + 1, state, remaining - candidates[i])     # 2. RECURSE: pass `i + 1` (each index used at most once)
            state.pop()                                            # 3. UNCHOOSE

    backtrack(start_index=0, state=[], remaining=target)
    return results
