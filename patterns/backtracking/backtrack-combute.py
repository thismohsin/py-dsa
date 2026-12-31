# input: choices = (1, 2, 3), k = 2
# output: [(1, 2), (1, 3), (2, 3)]   --> Formula: n! / (k!(n - k)!) = 3! / (2! * 1!) = 3
# ###
# choices = (1, 2, 3)
# state = []
# results = []
# is_complete : len(state) == 2
# ###

# START: state = [], results = [], start_index = 0
# │
# ├── 1. CHOOSE 1 (i=0) ──► state =, passes start_index = 1
# │   │
# │   ├── 2. CHOOSE 2 (i=1) ──► state = [1, 2]
# │   │   └── BASE CASE HIT (len == 2):
# │   │       results.append(state.copy()) ──► results = [[1, 2]]
# │   │       return to parent
# │   │   ◄── 3. UNCHOOSE (pop 2) ──► state = [1]
# │   │
# │   └── 2. CHOOSE 3 (i=2) ──► state = [1, 3]
# │       └── BASE CASE HIT (len == 2):
# │           results.append(state.copy()) ──► results = [[1, 2], [1, 3]]
# │           return to parent
# │       ◄── 3. UNCHOOSE (pop 3) ──► state = [1]
# │
# ├── ◄── 3. UNCHOOSE (pop 1) ──► state = []  (Clean slate for next branch!)
# │
# ├── 1. CHOOSE 2 (i=1) ──► state =, passes start_index = 2 (NEVER looks back at 1!)
# │   │
# │   └── 2. CHOOSE 3 (i=2) ──► state = [2, 3]
# │       └── BASE CASE HIT (len == 2):
# │           results.append(state.copy()) ──► results = [[1, 2], [1, 3], [2, 3]]
# │           return to parent
# │       ◄── 3. UNCHOOSE (pop 3) ──► state = [2]
# │
# ├── ◄── 3. UNCHOOSE (pop 2) ──► state = []  (Clean slate for next branch!)
# │
# ├── 1. CHOOSE 3 (i=2) ──► state =, passes start_index = 3
# │   └── (range(3, 3) is empty! Loop ends immediately — cannot form length 2)
# │
# └── ◄── 3. UNCHOOSE (pop 3) ──► state = []
#
# END: return results ──► [[1, 2], [1, 3], [2, 3]]

# state visits       : [] -> [1] -> [1, 2] -> [1] -> [1, 3] -> [1] -> []
#                         -> [2] -> [2, 3] -> [2] -> []
#                         -> [3] -> []
# result condition   : len == 2  --> captures (1, 2), (1, 3), (2, 3)
#
# start              : state = []
# for loop (moves forward only):
#     1 pairs with [2, 3]  -->  state: [] -> [1] -> [1, 2]  -->  res: [[1, 2]]
#                               pop  : [1, 2x] -> [1]
#                          -->  state: [1] -> [1, 3]         -->  res: [[1, 2], [1, 3]]
#                               pop  : [1, 3x] -> [1x] -> []  (back to empty!)
#
#     2 pairs with [3]     -->  state: [] -> [2] -> [2, 3]  -->  res: [[1, 2], [1, 3], [2, 3]]
#                               pop  : [2, 3x] -> [2x] -> []  (back to empty!)
#
#     3 pairs with []      -->  state: [] -> [3] -> [3x] -> [] (nothing left after 3, ends empty!)
#
# final res: [[1, 2], [1, 3], [2, 3]]

#                                          [L0: ROOT CALL]
#                         backtrack(start=0, state=[], choices=[1,2,3], results=[])
#                                  /                |                \
#                                 /                 |                 \
#       ① i=0 (pick 1) ▼         /       ⑨ i=1 (pick 2) ▼             \ ⑭ i=2 (pick 3) ▼
#          state.append(1)      /           state.append(2)            \   state.append(3)
#                              /                    |                   \
#       ⑧ pop(1) ▲            /          ⑬ pop(2) ▲ |                    \ ⑮ pop(3) ▲
#          state=[]          /              state=[]|                     \   state=[]
#                           /                       |                      \
#            [L1: LEFT (start=1)]           [L1: MIDDLE (start=2)]     [L1: RIGHT (start=3)]
#       backtrack(start=1, state=[1],  backtrack(start=2, state=[2],  backtrack(start=3, state=[3],
#         choices=[1,2,3], res=[])       choices=[1,2,3], res=[...])    choices=[1,2,3], res=[...])
#               /          \                        |                              |
#              /            \                       |                              |
#  ② i=1 ▼    /              \ ⑤ i=2 ▼              | ⑩ i=2 ▼                      X (range(3,3) empty!
#  pick 2    /                \ pick 3              | pick 3                          returns immediately)
#           /                  \                    |
#  ④ pop(2)▲                    \ ⑦ pop(3)▲         | ⑫ pop(3)▲
#  state=[1]                     \ state=[1]        | state=[2]
#         /                       \                 |
#    [L2: LEAF]               [L2: LEAF]       [L2: LEAF]
# backtrack(start=2,       backtrack(start=3,  backtrack(start=3,
#   state=[1, 2],            state=[1, 3],       state=[2, 3],
#   choices=[1,2,3],         choices=[1,2,3],    choices=[1,2,3],
#   results=[])              results=[[1,2]])    results=[[1,2],[1,3]])
#        |                        |                 |
# ③ BASE CASE!             ⑥ BASE CASE!      ⑪ BASE CASE!
# res.append([1, 2])       res.append([1, 3]) res.append([2, 3])
# (returns up to L1)       (returns up to L1) (returns up to L1)
#
# ========================================================================================
# FINAL STATE WHEN ROOT FINISHES:
#   state   = []                               (completely unwound back to empty)
#   choices = [1, 2, 3]                        (never modified)
#   results = [[1, 2], [1, 3], [2, 3]]         (all 3! / (2!(3-2)!) = 3 combinations)
# ========================================================================================

def backtrack(start_index, state, choices, k, results):
    if len(state) == k:                                      # Base case: combination has k items
        results.append(state.copy())                         # Freeze snapshot before pop() empties state
        return

    for i in range(start_index, len(choices)):               # Only look FORWARD from start_index (no backward pairs!)
        state.append(choices[i])                             # 1. CHOOSE
        backtrack(i + 1, state, choices, k, results)         # 2. RECURSE: pass i + 1 so next level only picks later items
        state.pop()                                          # 3. UNCHOOSE (undo on return)

# --- Example Run ---
results = []
backtrack(start_index=0, state=[], choices=[1, 2, 3], k=2, results=results)
# Output: [[1, 2], [1, 3], [2, 3]]
