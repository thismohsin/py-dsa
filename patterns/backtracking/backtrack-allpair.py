



#                                            [L0: ROOT CALL]
#                             backtrack(state=[], choices=[1, 2], results=[])
#                                            /              \
#                                           /                \
#                ① choice=1 ▼              /                  \      ⑨ choice=2 ▼
#                   state.append(1)       /                    \        state.append(2)
#                                        /                      \
#                ⑧ return & pop(1) ▲    /                        \    ⑯ return & pop(2) ▲
#                   state becomes []   /                          \      state becomes []
#                                     /                            \
#                      [L1: LEFT CHILD CALL]                  [L1: RIGHT CHILD CALL]
#                backtrack(state=[1], choices=[1, 2],       backtrack(state=[2], choices=[1, 2],
#                          results=[])                        results=[[1, 1], [1, 2]])
#                          /          \                               /          \
#                         /            \                             /            \
#          ② choice=1 ▼  /              \ ⑤ choice=2 ▼              / ⑩ choice=1 ▼ \ ⑬ choice=2 ▼
#          state.append(1)               \ state.append(2)         / state.append(1) \ state.append(2)
#                       /                 \                       /                   \
#          ④ pop(1) ▲  /                   \ ⑦ pop(2) ▲          / ⑫ pop(1) ▲          \ ⑮ pop(2) ▲
#          state=[1]  /                     \ state=[1]         / state=[2]             \ state=[2]
#                    /                       \                 /                         \
#            [L2: LEAF]                [L2: LEAF]        [L2: LEAF]                [L2: LEAF]
#     backtrack(state=[1, 1],   backtrack(state=[1, 2],   backtrack(state=[2, 1],   backtrack(state=[2, 2],
#       choices=[1, 2],           choices=[1, 2],           choices=[1, 2],           choices=[1, 2],
#       results=[])               results=[[1, 1]])         results=[[1, 1],          results=[[1, 1],
#                                                                    [1, 2]]),
#                                                                                              [2, 1]])
#                |                         |                       |                         |
#         ③ BASE CASE!              ⑥ BASE CASE!            ⑪ BASE CASE!              ⑭ BASE CASE!
#         len(state) == 2           len(state) == 2         len(state) == 2           len(state) == 2
#         res.append([1, 1])        res.append([1, 2])      res.append([2, 1])        res.append([2, 2])
#         res = [[1, 1]]            res = [[1,1],[1,2]]     res = [...,[2,1]]         res = [...,[2,2]]
#         (returns up to L1)        (returns up to L1)      (returns up to L1)        (returns up to L1)

# ========================================================================================
# FINAL STATE WHEN ROOT FINISHES:
#   state   = []                              (completely unwound back to empty)
#   choices = [1, 2]                          (never modified)
#   results = [[1, 1], [1, 2], [2, 1], [2, 2]] (all 2^2 = 4 pairs returned)
# ========================================================================================

# input: [1, 2]
# output: [[1, 1], [1, 2], [2, 1], [2, 2]]
# ###
# choices = [1, 2]
# state = []
# results = []
# is_complete : len(state) == len(choices)
# ###

# START: state = [], results = []
# │
# ├── 1. CHOOSE 1 ──► state = [1]
# │   │
# │   ├── 2. CHOOSE 1 ──► state = [1, 1]  (ALLOWED! No duplicate check)
# │   │   └── BASE CASE HIT (len == 2):
# │   │       results.append(state.copy()) ──► results = [[1, 1]]
# │   │       return to parent
# │   │   ◄── 3. UNCHOOSE (pop 1) ──► state = [1]
# │   │
# │   └── 2. CHOOSE 2 ──► state = [1, 2]
# │       └── BASE CASE HIT (len == 2):
# │           results.append(state.copy()) ──► results = [[1, 1], [1, 2]]
# │           return to parent
# │       ◄── 3. UNCHOOSE (pop 2) ──► state = [1]
# │
# ├── ◄── 3. UNCHOOSE (pop 1) ──► state = []  (Clean slate for next branch!)
# │
# ├── 1. CHOOSE 2 ──► state = [2]
# │   │
# │   ├── 2. CHOOSE 1 ──► state = [2, 1]
# │   │   └── BASE CASE HIT (len == 2):
# │   │       results.append(state.copy()) ──► results = [[1, 1], [1, 2], [2, 1]]
# │   │       return to parent
# │   │   ◄── 3. UNCHOOSE (pop 1) ──► state = [2]
# │   │
# │   └── 2. CHOOSE 2 ──► state = [2, 2]  (ALLOWED! No duplicate check)
# │       └── BASE CASE HIT (len == 2):
# │           results.append(state.copy()) ──► results = [[1, 1], [1, 2], [2, 1], [2, 2]]
# │           return to parent
# │       ◄── 3. UNCHOOSE (pop 2) ──► state = [2]
# │
# └── ◄── 3. UNCHOOSE (pop 2) ──► state = []
#
# END: return results ──► [[1, 1], [1, 2], [2, 1], [2, 2]]


# state visits       : [] -> [1] -> [1, 1] -> [1] -> [1, 2] -> [1] -> []
#                         -> [2] -> [2, 1] -> [2] -> [2, 2] -> [2] -> []
# result condition   : len == 2  --> captures, [1, 2], [2, 1], [2, 2]
#
# start              : state = []
# for loop:
#     1 breaks into 1 with [1, 2]  -->  state: [] -> [1] -> [1, 1]  -->  res: [[1, 1]]
#                                       pop  : [1, 1x] -> [1]
#                                  -->  state: [1] -> [1, 2]         -->  res: [[1, 1], [1, 2]]
#                                       pop  : [1, 2x] -> [1x] -> []  (back to empty!)
#
#     2 breaks into 2 with [1, 2]  -->  state: [] -> [2] -> [2, 1]  -->  res: [[1, 1], [1, 2], [2, 1]]
#                                       pop  : [2, 1x] -> [2]
#                                  -->  state: [2] -> [2, 2]         -->  res: [[1, 1], [1, 2], [2, 1], [2, 2]]
#                                       pop  : [2, 2x] -> [2x] -> []  (ends empty!)
#
# final res: [[1, 1], [1, 2], [2, 1], [2, 2]]


# # Initial Call
# results = []
# backtrack([], [1, 2], results)
#
# backtrack(state=[], choices=[1, 2], results=[])                      <-- L0
# ├── choice = 1 ──► state becomes [1]
# │   └── backtrack(state=[1], choices=[1, 2], results=[])             <-- L1
# │       ├── choice = 1 ──► state becomes [1, 1]
# │       │   └── backtrack(state=[1, 1], ...)                         <-- L2 (SAVES)
# │       │   ◄── pop() -> state is [1]
# │       └── choice = 2 ──► state becomes [1, 2]
# │           └── backtrack(state=[1, 2], ...)                         <-- L2 (SAVES)
# │           ◄── pop() -> state is [1]
# │   ◄── pop() -> state is []
# │
# └── choice = 2 ──► state becomes [2]
#     └── backtrack(state=[2], choices=[1, 2], results=[[1, 1], [1, 2]]) <-- L1
#         ├── choice = 1 ──► state becomes [2, 1]
#         │   └── backtrack(state=[2, 1], ...)                         <-- L2 (SAVES)
#         │   ◄── pop() -> state is [2]
#         └── choice = 2 ──► state becomes [2, 2]
#             └── backtrack(state=[2, 2], ...)                         <-- L2 (SAVES)
#             ◄── pop() -> state is [2]
#     ◄── pop() -> state is []


def backtrack(state, choices, results):
    if len(state) == 2:                  # Base case: path is full
        results.append(state.copy())     # .copy() freezes current pair before pop() empties state
        return

    for choice in choices:               # Always loops through [1, 2]
        # No `if choice in state:` check here!
        # Every level can pick 1 or 2 again, allowing [1, 1] and.

        state.append(choice)               # 1. CHOOSE
        backtrack(state, choices, results) # 2. RECURSE (go deeper)
        state.pop()                        # 3. UNCHOOSE (undo on return)
