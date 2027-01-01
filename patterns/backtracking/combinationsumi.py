# candidates =, target = 7
# index:        0  1  2  3
#
# HOW TO READ THIS TREE:
#   • Each [L#] node = ONE actual call to backtrack(start, state, rem)
#   • [X -> BREAK!]  = happens INSIDE that node's for-loop (NO child call made!)

#                                              [L0: ROOT CALL]
#                                  backtrack(start=0, state=[], rem=7)
#               ____________________________/         |            \___________________________
#              /                                      |                                        \
#             /                                       |                                         \
#   ① i=0 (pick 2) ▼                        ⑨ i=1 (pick 3) ▼             ⑫ i=2 (pick 6) ▼    ⑭ i=3 (pick 7) ▼
#     state=[2], rem=5                        state=[3], rem=4             state=[6], rem=1    state=[7], rem=0
#     ⑧ pop(2) ▲                              ⑪ pop(3) ▲                   ⑬ pop(6) ▲          ⑯ pop(7) ▲
#            |                                        |                            |                   |
#            v                                        v                            v                   v
#   +-----------------------------------+   +-----------------------+    +-----------------+   +-----------------+
#   |         [L1: start=0]             |   |     [L1: start=1]     |    |   [L1: start=2] |   | [L1: BASE CASE] |
#   |     state=[2], rem=5              |   |   state=[3], rem=4    |    | state=[6], rem=1|   |state=[7], rem=0 |
#   +-----------------------------------+   +-----------------------+    +-----------------+   +-----------------+
#          /                     \                    |                            |                   |
#   ② i=0 (pick 2) ▼      ⑦ i=1 (pick 3) ▼    ⑩ i=1 (pick 3) ▼             loop i=2:           ⑮ res.append([7])
#     state=[2,2], rem=3    state=[2,3], rem=2  state=[3,3], rem=1           cand=6 > rem=1      (returns up ▲)
#          |                     |                    |                      [X -> BREAK!]
#          v                     v                    v                      (skips 7;
#   +------------------+  +--------------+     +--------------+               returns up ▲)
#   |  [L2: start=0]   |  | [L2: start=1]|     | [L2: start=1]|
#   |state=[2,2], rem=3|  |state=[2,3],  |     |state=[3,3],  |
#   +------------------+  |   rem=2      |     |   rem=1      |
#       /          \      +--------------+     +--------------+
# ③ i=0 ▼        ⑤ i=1 ▼         |                    |
# pick 2         pick 3     loop i=1:            loop i=1:
# rem=1          rem=0        cand=3 > rem=2       cand=3 > rem=1
#   |              |          [X -> BREAK!]        [X -> BREAK!]
#   v              v          (skips 6,7;          (skips 6,7;
# +----------+ +----------+    pop(3) ▲)            pop(3) ▲)
# |[L3:st=0] | |[L3: BASE]|
# |[2,2,2]   | |[2,2,3]   |
# |rem=1     | |rem=0     |
# +----------+ +----------+
#   |              |
# ④ loop i=0:  ⑥ res.append
#   2 > 1        ([2, 2, 3])
#   [X->BREAK!]  (returns up ▲)
#   (pop 2 ▲)


# input: candidates =, target = 7
# output: [[2, 2, 3], [7]]   --> Rule: Reuse same element unlimited times; order doesn't matter!
# ###
# candidates  = [2, 3, 6, 7]
# state       = []
# results     = []
# is_complete : remaining == 0  (success!)  |  candidates[i] > remaining  (prune -> break!)
# ###
# input: candidates = (2, 3, 6, 7), target = 7
# output: [[2, 2, 3], [7]]
# ###
# candidates  = (2, 3, 6, 7)  (sorted so cand > rem breaks early)
# index       =  0  1  2  3
# state       = []
# results     = []
# is_complete : remaining == 0 (SAVE!)  |  cand > remaining (REJECT & BREAK!)
# ###

# ============================================================================================================
# 1. WIDE CALL-STACK TREE (Shows every attempted `+cand` check vs. actual recursive call)
# ============================================================================================================
#
#                                              [L0: ROOT CALL]
#                                  backtrack(start=0, state=[], rem=7)
#               ____________________________/         |            \___________________________
#              /                                      |                                        \
#             /                                       |                                         \
#   ① i=0 (+2 <= 7) ▼                       ⑩ i=1 (+3 <= 7) ▼             ⑭ i=2 (+6 <= 7) ▼    ⑯ i=3 (+7 <= 7) ▼
#     state=[2], rem=5                        state=[3], rem=4             state=[6], rem=1    state=[7], rem=0
#     ⑨ pop(2) ▲                              ⑬ pop(3) ▲                   ⑮ pop(6) ▲          ⑱ pop(7) ▲
#            |                                        |                            |                   |
#            v                                        v                            v                   v
#   +-----------------------------------+   +-----------------------+    +-----------------+   +-----------------+
#   |         [L1: start=0]             |   |     [L1: start=1]     |    |   [L1: start=2] |   | [L1: BASE CASE] |
#   |     state=[2], rem=5              |   |   state=[3], rem=4    |    | state=[6], rem=1|   |state=[7], rem=0 |
#   +-----------------------------------+   +-----------------------+    +-----------------+   +-----------------+
#          /             |       \                |             \                  |                   |
#   ② i=0 (+2<=5)▼  ⑦ i=1(+3<=5)▼ \        ⑪ i=1(+3<=4)▼   ⑫ loop i=2:       loop i=2:           ⑰ res.append([7])
#   state=[2,2],    state=[2,3],   \       state=[3,3],    try +6 ->?  try +6 ->?  (returns up ▲)
#     rem=3           rem=2         \        rem=1         6 > rem=4!        6 > rem=1!
#        |               |           \          |          [REJECT & BREAK]  [REJECT & BREAK]
#        v               v            \         v          (skips 7; pops 3▲)(skips 7; pops 6▲)
#   +---------------+ +------------+   \   +------------+
#   | [L2: start=0] | |[L2:start=1]|    \  |[L2:start=1]|
#   |state=[2,2],   | |state=[2,3],|     \ |state=[3,3],|
#   |  rem=3        | |  rem=2     |      \|  rem=1     |
#   +---------------+ +------------+       +------------+
#      /     |      \        |                   |
# ③ i=0▼  ⑤ i=1▼   loop   loop i=1:           loop i=1:
# +2<=3   +3<=3    i=2:   try +3->[2,3,3]?    try +3->[3,3,3]?
# rem=1   rem=0   try +6? 3 > rem=2!          3 > rem=1!
#   |       |     6>rem=3![REJECT & BREAK]    [REJECT & BREAK]
#   v       v     [BREAK] (skips 6,7;         (skips 6,7;
# +------+ +------+        pops 3 ▲)           pops 3 ▲)
# |[L3]  | |[L3]  |
# |[2,2,2| |[2,2,3|
# |rem=1 | |rem=0 |
# +------+ +------+
#   |        |
# ④ loop   ⑥ res.append
#   i=0:     ([2,2,3])
# try +2->   (returns ▲)
#?
# 2 > rem=1!
# [REJECT & BREAK]
# (pops 2 ▲)

# ============================================================================================================
# 2. VERTICAL EXECUTION TRACE (Shows every attempted `+cand` check vs. actual recursive call)
# ============================================================================================================
#
# START: state = [], results = [], start_index = 0, rem = 7
# │
# ├── 1. CHOOSE 2 (i=0: 2 <= 7) ──► state =, start = 0, rem = 5
# │   │
# │   ├── 2. CHOOSE 2 (i=0: 2 <= 5) ──► state =, start = 0, rem = 3
# │   │   │
# │   │   ├── 3. CHOOSE 2 (i=0: 2 <= 3) ──► state =, start = 0, rem = 1
# │   │   │   └── loop i=0: try +2 (would be) ──► 2 > rem=1! [REJECT & BREAK] (skips 3,6,7; no child call)
# │   │   │   ◄── UNCHOOSE (pop 2) ──► state =, rem = 3
# │   │   │
# │   │   ├── 3. CHOOSE 3 (i=1: 3 <= 3) ──► state =, start = 1, rem = 0
# │   │   │   └── BASE CASE HIT (rem == 0): results.append([2, 2, 3]) ──► results = [[2, 2, 3]]
# │   │   │   ◄── UNCHOOSE (pop 3) ──► state =, rem = 3
# │   │   │
# │   │   └── loop i=2: try +6 (would be) ──► 6 > rem=3! [REJECT & BREAK] (skips 6,7)
# │   │   ◄── UNCHOOSE (pop 2) ──► state =, rem = 5
# │   │
# │   ├── 2. CHOOSE 3 (i=1: 3 <= 5) ──► state =, start = 1, rem = 2
# │   │   └── loop i=1: try +3 (would be) ──► 3 > rem=2! [REJECT & BREAK] (skips 6,7; no child call)
# │   │   ◄── UNCHOOSE (pop 3) ──► state =, rem = 5
# │   │
# │   └── loop i=2: try +6 (would be) ──► 6 > rem=5! [REJECT & BREAK] (skips 6,7)
# │
# ├── ◄── UNCHOOSE (pop 2) ──► state = [], rem = 7  (Clean slate for next branch!)
# │
# ├── 1. CHOOSE 3 (i=1: 3 <= 7) ──► state =, start = 1 (2 is locked out!), rem = 4
# │   │
# │   ├── 2. CHOOSE 3 (i=1: 3 <= 4) ──► state =, start = 1, rem = 1
# │   │   └── loop i=1: try +3 (would be) ──► 3 > rem=1! [REJECT & BREAK] (skips 6,7; no child call)
# │   │   ◄── UNCHOOSE (pop 3) ──► state =, rem = 4
# │   │
# │   └── loop i=2: try +6 (would be) ──► 6 > rem=4! [REJECT & BREAK] (skips 6,7)
# │
# ├── ◄── UNCHOOSE (pop 3) ──► state = [], rem = 7  (Clean slate for next branch!)
# │
# ├── 1. CHOOSE 6 (i=2: 6 <= 7) ──► state =, start = 2 (2,3 locked out!), rem = 1
# │   └── loop i=2: try +6 (would be) ──► 6 > rem=1! [REJECT & BREAK] (skips 7; no child call)
# │
# ├── ◄── UNCHOOSE (pop 6) ──► state = [], rem = 7  (Clean slate for next branch!)
# │
# ├── 1. CHOOSE 7 (i=3: 7 <= 7) ──► state =, start = 3, rem = 0
# │   └── BASE CASE HIT (rem == 0): results.append([7]) ──► results = [[2, 2, 3], [7]]
# │
# └── ◄── UNCHOOSE (pop 7) ──► state = [], rem = 7
#
# END: return results ──► [[2, 2, 3], [7]]


# =========================================================================================================================================================================
# 1. EXTRA-WIDE CALL-STACK TREE: candidates = (2, 3, 6, 7), target = 7
#    • Every [L#] box = ONE actual recursive call to backtrack(start, state, rem)
#    • `try +X` lines = checked INSIDE that node's for-loop BEFORE append() (NO child call made!)
# =========================================================================================================================================================================
#
#                                                                          [L0: ROOT CALL]
#                                                              backtrack(start=0, state=(), rem=7)
#                                        __________________________________/        |        \__________________________________
#                                       /                                           |                                           \
#                                      /                                            |                                            \
#            ① i=0 (+2 <= 7) ▼        /                   ⑩ i=1 (+3 <= 7) ▼         |         ⑭ i=2 (+6 <= 7) ▼                   \ ⑯ i=3 (+7 <= 7) ▼
#              state=(2), rem=5      /                      state=(3), rem=4        |           state=(6), rem=1                   \   state=(7), rem=0
#              ⑨ pop(2) ▲           /                       ⑬ pop(3) ▲              |           ⑮ pop(6) ▲                          \  ⑱ pop(7) ▲
#                                  /                                                |                                                \
#                                 v                                                 v                                                 v
#     +-------------------------------------------------------+       +-------------------------------+       +-----------------------+   +-----------------------+
#     |                     [L1: start=0]                     |       |         [L1: start=1]         |       |      [L1: start=2]    |   |    [L1: BASE CASE]    |
#     |                 state=(2), rem=5                      |       |       state=(3), rem=4        |       |    state=(6), rem=1   |   |   state=(7), rem=0    |
#     +-------------------------------------------------------+       +-------------------------------+       +-----------------------+   +-----------------------+
#               /                         |                \                  |                \                        |                           |
#     ② i=0 (+2 <= 5) ▼         ⑦ i=1 (+3 <= 5) ▼     loop i=2:       ⑪ i=1 (+3 <= 4) ▼    loop i=2:                loop i=2:                   ⑰ res.append((7))
#       state=(2,2), rem=3        state=(2,3), rem=2    try +6 ->       state=(3,3), rem=1   try +6 ->                try +6 ->                   (returns up ▲)
#       ⑧ pop(2) ▲                ⑧ pop(3) ▲            (2,6)?          ⑫ pop(3) ▲           (3,6)?                   (6,6)?
#              |                          |             6 > rem=5!             |             6 > rem=4!               6 > rem=1!
#              v                          v             [REJECT & BREAK]       v             [REJECT & BREAK]         [REJECT & BREAK]
#     +-------------------------------+ +-------------------+         +-------------------+  (skips 7; pops 3 ▲)      (skips 7; pops 6 ▲)
#     |         [L2: start=0]         | |   [L2: start=1]   |         |   [L2: start=1]   |
#     |      state=(2,2), rem=3       | | state=(2,3), rem=2|         | state=(3,3), rem=1|
#     +-------------------------------+ +-------------------+         +-------------------+
#          /             |           \            |                             |
#   ③ i=0(+2<=3)▼  ⑤ i=1(+3<=3)▼  loop i=2:   loop i=1:                     loop i=1:
#   state=(2,2,2), state=(2,2,3), try +6 ->   try +3 ->                     try +3 ->
#     rem=1          rem=0        (2,2,6)?    (2,3,3)?                      (3,3,3)?
#   ④ pop(2) ▲     ⑥ pop(3) ▲     6 > rem=3!  3 > rem=2!                    3 > rem=1!
#        |              |         [BREAK]     [REJECT & BREAK]              [REJECT & BREAK]
#        v              v                     (skips 6,7; pops 3 ▲)         (skips 6,7; pops 3 ▲)
#   +------------+ +------------+
#   |[L3: st=0]  | |[L3: BASE]  |
#   |state=      | |state=      |
#   |  (2,2,2)   | |  (2,2,3)   |
#   |rem=1       | |rem=0       |
#   +------------+ +------------+
#        |              |
#   loop i=0:      res.append(
#   try +2 ->        (2,2,3))
#   (2,2,2,2)?     (returns ▲)
#   2 > rem=1!
#   [REJECT & BREAK]
#   (skips 3,6,7; pops 2 ▲)
# ========================================================================================
# FINAL STATE WHEN ROOT FINISHES:
#   state      = []                            (completely unwound back to empty)
#   candidates = [2, 3, 6, 7]                  (sorted first so cand > rem breaks early)
#   results    = [[2, 2, 3], [7]]              (all 2 unique combinations summing to 7)
# ========================================================================================



# =========================================================================================================================================================================
# 2. CLEANED-UP STATE VISITS & FOR-LOOP TRACE (No missing brackets, explicit `try +X` rejections)
# =========================================================================================================================================================================
#
# state visits       : () -> (2) -> (2,2) -> (2,2,2) [try +2? 2>1 BREAK!] -> (2,2)
#                                         -> (2,2,3) [rem==0 SAVE!]       -> (2,2) -> (2)
#                                -> (2,3) [try +3? 3>2 BREAK!] -> (2) -> ()
#                         -> (3) -> (3,3) [try +3? 3>1 BREAK!] -> (3) -> ()
#                         -> (6) [try +6? 6>1 BREAK!] -> ()
#                         -> (7) [rem==0 SAVE!] -> ()
#
# result condition   : rem == 0  --> captures (2, 2, 3) and (7)
#
# start              : state = (), rem = 7
# for loop (passes i, NOT i+1, so current item stays reusable; earlier items stay locked out):
#     2 explores (2, 3, 6, 7)  -->  state: () -> (2) -> (2,2) -> (2,2,2) -> try +2 (2,2,2,2)?  (REJECT & BREAK: 2 > rem=1)
#                                   pop  : (2,2,2x) -> (2,2)
#                              -->  state: (2,2) -> (2,2,3)                                   -->  res: [(2, 2, 3)]
#                                   pop  : (2,2,3x) -> (2,2) -> try +6 (2,2,6)?               (REJECT & BREAK: 6 > rem=3)
#                                   pop  : (2,2x) -> (2)
#                              -->  state: (2) -> (2,3) -> try +3 (2,3,3)?                    (REJECT & BREAK: 3 > rem=2)
#                                   pop  : (2,3x) -> (2) -> try +6 (2,6)?                     (REJECT & BREAK: 6 > rem=5)
#                                   pop  : (2x) -> ()                                         (back to empty!)
#
#     3 explores (3, 6, 7)     -->  state: () -> (3) -> (3,3) -> try +3 (3,3,3)?              (REJECT & BREAK: 3 > rem=1)
#                                   pop  : (3,3x) -> (3) -> try +6 (3,6)?                     (REJECT & BREAK: 6 > rem=4)
#                                   pop  : (3x) -> ()                                         (back to empty!)
#
#     6 explores (6, 7)        -->  state: () -> (6) -> try +6 (6,6)?                         (REJECT & BREAK: 6 > rem=1)
#                                   pop  : (6x) -> ()                                         (back to empty!)
#
#     7 explores (7)           -->  state: () -> (7)                                          -->  res: [(2, 2, 3), (7)]
#                                   pop  : (7x) -> ()                                         (back to empty!)
#
# final res: [(2, 2, 3), (7)]



def combinationSum(candidates: list[int], target: int) -> list[list[int]]:
    candidates.sort()                                        # Sort so cand > rem can break early
    results = []

    def backtrack(start_index: int, state: list[int], remaining: int) -> None:
        if remaining == 0:                                   # Base case: exact target reached
            results.append(state.copy())                     # Freeze snapshot before pop() empties state
            return

        for i in range(start_index, len(candidates)):        # Move forward only (prevents [3,2,2] dupes)
            if candidates[i] > remaining:                    # Prune: sorted list means all later items overshoot
                break

            state.append(candidates[i])                      # 1. CHOOSE
            backtrack(i, state, remaining - candidates[i])   # 2. RECURSE: pass `i` (NOT `i + 1`) to allow reuse
            state.pop()                                      # 3. UNCHOOSE (undo on return)

    backtrack(start_index=0, state=[], remaining=target)
    return results

# --- Example Run ---
# combinationSum([2, 3, 6, 7], 7) -> [[2, 2, 3], [7]]

