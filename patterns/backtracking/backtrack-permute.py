# START: state = [], results = []
# │
# ├── 1. CHOOSE 1 ──► state = [1]
# │   │
# │   ├── (choice 1 skipped: is_valid is False)
# │   │
# │   └── 2. CHOOSE 2 ──► state = [1, 2]
# │       │
# │       └── BASE CASE HIT (len == 2):
# │           results.append(state.copy()) ──► results = [[1, 2]]
# │           return to parent
# │       │
# │       ◄── 3. UNCHOOSE (pop 2) ──► state = [1]
# │
# ├── ◄── 3. UNCHOOSE (pop 1) ──► state = []  (Clean slate for next branch!)
# │
# ├── 1. CHOOSE 2 ──► state = [2]
# │   │
# │   ├── 2. CHOOSE 1 ──► state = [2, 1]
# │   │   │
# │   │   └── BASE CASE HIT (len == 2):
# │   │       results.append(state.copy()) ──► results = [[1, 2], [2, 1]]
# │   │       return to parent
# │   │   │
# │   │   ◄── 3. UNCHOOSE (pop 1) ──► state = [2]
# │   │
# │   └── (choice 2 skipped: is_valid is False)
# │
# └── ◄── 3. UNCHOOSE (pop 2) ──► state = []
#
# END: return results ──► [[1, 2], [2, 1]]

# input: [1, 2]
# output: [[1, 2], [2, 1]]
# ###
# choices = [1, 2]
# state = []
# results = []
# is_complete : len(state) == len(choices)
# ###


# state visits       : [] -> [1] -> [1, 2] -> [1] -> [] -> [2] -> [2, 1] -> [2] -> []
# result condition   : len == 2  --> captures [1, 2] and [2, 1]
#
# start              : state = []
# for loop:
#     1 breaks into 1 with [1, 2]  -->  state: [] -> [1] -> [1, 2]  -->  res: [[1, 2]]
#                                       pop  : [1, 2x] -> [1] -> []  (back to empty!)
#
#     2 breaks into 2 with [1, 2]  -->  state: [] -> [2] -> [2, 1]  -->  res: [[1, 2], [2, 1]]
#                                       pop  : [2, 1x] -> [2] -> []  (ends empty!)
#
# final res: [[1, 2], [2, 1]]

#
#                                      [L0: ROOT CALL]
#                       backtrack(state=[], choices=[1, 2], results=[])
#                                      /              \
#                                     /                \
#          ① choice=1 (valid) ▼     /                  \      ⑦ choice=2 (valid) ▼
#             state.append(1)       /                    \        state.append(2)
#                                  /                      \
#          ⑥ return & pop(1) ▲    /                        \    ⑫ return & pop(2) ▲
#             state becomes []   /                          \      state becomes []
#                               /                            \
#                [L1: LEFT CHILD CALL]                  [L1: RIGHT CHILD CALL]
#          backtrack(state=[1], choices=[1, 2],       backtrack(state=[2], choices=[1, 2],
#                    results=[])                                results=[[1, 2]])
#                    /          \                               /          \
#                   /            \                             /            \
#    ② choice=1    /              \ ③ choice=2 ▼             / ⑧ choice=1 ▼ \ ⑪ choice=2
#    (1 in)        /                \ state.append(2)        / state.append(1) \ (2 in)
#    SKIP!        /                  \                      /                    \ SKIP!
#                /                    \                    /                      \
#               X       ⑤ return &     \                  /    ⑩ return &          X
#                         pop(2) ▲      \                /       pop(1) ▲
#                         state=[1]      \              /        state=[2]
#                                         \            /
#                              [L2: LEAF]                [L2: LEAF]
#                       backtrack(state=[1, 2],   backtrack(state=[2, 1],
#                         choices=[1, 2],           choices=[1, 2],
#                         results=[])               results=[[1, 2]])
#
#                                |                         |
#                         ④ BASE CASE HIT!          ⑨ BASE CASE HIT!
#                         len(state) == 2           len(state) == 2
#                         results.append([1, 2])    results.append([2, 1])
#                         results = [[1, 2]]        results = [[1, 2], [2, 1]]
#                         (returns up to L1)        (returns up to L1)
#
#
# ========================================================================================
# FINAL STATE WHEN ROOT FINISHES:
#   state   = []              (completely unwound back to empty)
#   choices = [1, 2]          (never modified)
#   results = [[1, 2], [2, 1]] (final output returned)
# ========================================================================================


# # Initial Call
# results = []
# backtrack([], [1, 2], results)
#
# backtrack(state=[], choices=[1, 2], results=[])               <-- L0
# ├── choice = 1 (not in []) ──► state becomes [1]
# │   └── backtrack(state=[1], choices=[1, 2], results=[])      <-- L1
# │       ├── choice = 1 (already in [1] ──► SKIP!)
# │       └── choice = 2 (not in) ──► state becomes [1, 2]
# │           └── backtrack(state=[1, 2], choices=[1, 2], results=[]) <-- L2 (SAVES)
# │       ◄── pop() -> state is [1]
# │   ◄── pop() -> state is []
# │
# └── choice = 2 (not in []) ──► state becomes [2]
#     └── backtrack(state=[2], choices=[1, 2], results=[[1, 2]]) <-- L1
#         ├── choice = 1 (not in) ──► state becomes [2, 1]
#         │   └── backtrack(state=[2, 1], choices=[1, 2], results=[[1, 2]]) <-- L2 (SAVES)
#         └── choice = 2 (already in [2] ──► SKIP!)
#         ◄── pop() -> state is [2]
#     ◄── pop() -> state is []

def backtrack(state, choices, results):
    if len(state) == 2:                  # Base case: path is full
        results.append(state.copy())     # .copy() freezes [1, 2] before pop() empties state
        return

    for choice in choices:               # Always loops through [1, 2]
        if choice in state:
            continue                     # Blocks duplicates like [1, 1] or [2, 2]

        state.append(choice)               # 1. CHOOSE
        backtrack(state, choices, results) # 2. RECURSE (go deeper)
        state.pop()                        # 3. UNCHOOSE (undo on return)

## LIKE OTHER

# input: choices =, k = 2
# output: [[1, 2], [1, 3], [2, 1], [2, 3], [3, 1], [3, 2]]
# ###
# choices = [1, 2, 3]
# state = []
# results = []
# is_complete : len(state) == 2  (k = 2)
# ###

# START: state = [], results = []
# │
# ├── 1. CHOOSE 1 ──► state = [1]
# │   ├── (choice 1 skipped: blocks duplicate)
# │   ├── 2. CHOOSE 2 ──► state = [1, 2] ──► BASE CASE: results.append([1, 2]) ──► pop 2 -> [1]
# │   └── 2. CHOOSE 3 ──► state = [1, 3] ──► BASE CASE: results.append([1, 3]) ──► pop 3 -> [1]
# ├── ◄── 3. UNCHOOSE (pop 1) ──► state = []  (Clean slate!)
# │
# ├── 1. CHOOSE 2 ──► state = [2]
# │   ├── 2. CHOOSE 1 ──► state = [2, 1] ──► BASE CASE: results.append([2, 1]) ──► pop 1 -> [2]
# │   ├── (choice 2 skipped: blocks duplicate)
# │   └── 2. CHOOSE 3 ──► state = [2, 3] ──► BASE CASE: results.append([2, 3]) ──► pop 3 -> [2]
# ├── ◄── 3. UNCHOOSE (pop 2) ──► state = []  (Clean slate!)
# │
# ├── 1. CHOOSE 3 ──► state = [3]
# │   ├── 2. CHOOSE 1 ──► state = [3, 1] ──► BASE CASE: results.append([3, 1]) ──► pop 1 -> [3]
# │   ├── 2. CHOOSE 2 ──► state = [3, 2] ──► BASE CASE: results.append([3, 2]) ──► pop 2 -> [3]
# │   └── (choice 3 skipped: blocks duplicate)
# └── ◄── 3. UNCHOOSE (pop 3) ──► state = []
#
# END: return results ──► [[1, 2], [1, 3], [2, 1], [2, 3], [3, 1], [3, 2]]


# state visits       : [] -> [1] -> [1, 2] -> [1] -> [1, 3] -> [1] -> []
#                         -> [2] -> [2, 1] -> [2] -> [2, 3] -> [2] -> []
#                         -> [3] -> [3, 1] -> [3] -> [3, 2] -> [3] -> []
# result condition   : len == 2  --> captures 6 pairs (blocks, [2, 2], [3, 3])
#
# start              : state = []
# for loop:
#     1 breaks into 1 with [1, 2, 3]  -->  state: [] -> [1] -> [1, 2]  -->  res: [[1, 2]]
#                                          pop  : [1, 2x] -> [1]
#                                     -->  state: [1] -> [1, 3]         -->  res: [[1, 2], [1, 3]]
#                                          pop  : [1, 3x] -> [1x] -> []  (back to empty!)
#
#     2 breaks into 2 with [1, 2, 3]  -->  state: [] -> [2] -> [2, 1]  -->  res: [..., [2, 1]]
#                                          pop  : [2, 1x] -> [2]
#                                     -->  state: [2] -> [2, 3]         -->  res: [..., [2, 3]]
#                                          pop  : [2, 3x] -> [2x] -> []  (back to empty!)
#
#     3 breaks into 3 with [1, 2, 3]  -->  state: [] -> [3] -> [3, 1]  -->  res: [..., [3, 1]]
#                                          pop  : [3, 1x] -> [3]
#                                     -->  state: [3] -> [3, 2]         -->  res: [..., [3, 2]]
#                                          pop  : [3, 2x] -> [3x] -> []  (ends empty!)
#
# final res: [[1, 2], [1, 3], [2, 1], [2, 3], [3, 1], [3, 2]]
#                                                                          [L0: ROOT CALL]
#                                                          backtrack(state=[], choices=(1,2,3), results=[])
#                                                           /                     |                      \
#                                                          /                      |                       \
#                                                         /                       |                        \
#                         ① choice=1 (valid) ▼           /                        |                         \           ⑲ choice=3 (valid) ▼
#                            state.append(1)            /      ⑩ choice=2 ▼       |      ⑱ pop(2) ▲          \             state.append(3)
#                                                      /        state=[2]         |        state=[]            \
#                         ⑨ return & pop(1) ▲         /                           |                             \         ㉗ return & pop(3) ▲
#                            state becomes []        /                            |                              \           state becomes []
#                                                   /                             |                               \
#                                                  /                              |                                \
#                          [L1: LEFT CHILD CALL]                       [L1: MIDDLE CHILD CALL]                       [L1: RIGHT CHILD CALL]
#                      backtrack(state=[1], choices=(1,2,3),       backtrack(state=[2], choices=(1,2,3),         backtrack(state=[3], choices=(1,2,3),
#                                results=[])                                 results=[[1,2],[1,3]])                        results=[[1,2],[1,3],[2,1],[2,3]])
#                        /           |           \                   /            |            \                   /            |            \
#                       /            |            \                 /             |             \                 /             |             \
#  ② choice=1          /     ③ ▼     |             \ ⑥ ▼     ⑪ ▼   /      ⑭ choice=2             \ ⑮ ▼     ⑳ ▼   /      ㉓ ▼    |              \ ㉖ choice=3
#  (1 in state)       /    pick 2    |              \pick 3 pick 1/       (2 in state)            \pick 3 pick 1/      pick 2    |               \ (3 in state)
#  blocks [1,1]      /     ⑤ pop(2)▲ |               \⑧ pop(3)▲   ⑬ pop(1)▲                       \⑰ pop(3)▲   ㉒ pop(1)▲     ㉕ pop(2)▲        \ blocks [3,3]
#        X          /      state=[1] |                \state=[1]  state=[2]       X                \state=[2]  state=[3]     state=[3]          X
#                  /                 |                 \         /                                  \         /                |
#                 /                  |                  \       /                                    \       /                 |
#                        [L2: LEAF 1]          [L2: LEAF 2]        [L2: LEAF 3]              [L2: LEAF 4]        [L2: LEAF 5]          [L2: LEAF 6]
#                     backtrack(state=[1,2], backtrack(state=[1,3], backtrack(state=[2,1], backtrack(state=[2,3], backtrack(state=[3,1], backtrack(state=[3,2],
#                       choices=(1,2,3),       choices=(1,2,3),       choices=(1,2,3),       choices=(1,2,3),       choices=(1,2,3),       choices=(1,2,3),
#                       results=[])            res=[[1,2]])           res=[[1,2],[1,3]])     res=[...,[2,1]])     res=[...,[2,3]])     res=[...,[3,1]])
#                            |                      |                    |                        |                    |                      |
#                     ④ BASE CASE!           ⑦ BASE CASE!         ⑫ BASE CASE!             ⑯ BASE CASE!         ㉑ BASE CASE!           ㉔ BASE CASE!
#                     len(state) == 2        len(state) == 2      len(state) == 2          len(state) == 2      len(state) == 2        len(state) == 2
#                     res.append([1,2])      res.append([1,3])    res.append([2,1])        res.append([2,3])    res.append([3,1])      res.append([3,2])
#                     (returns to L1)        (returns to L1)      (returns to L1)          (returns to L1)      (returns to L1)        (returns to L1)
#
# ===============================================================================================================================================================
# FINAL STATE WHEN ROOT FINISHES:
#   state   = []                                                  (completely unwound back to empty)
#   choices = (1, 2, 3)                                           (never modified)
#   results = [[1, 2], [1, 3], [2, 1], [2, 3], [3, 1], [3, 2]]    (all 3! / (3 - 2)! = 6 permutations)
# ===============================================================================================================================================================



#                                                [L0: ROOT CALL]
#                                backtrack(state=[], choices=[1, 2, 3], results=[])
#                                  /                     |                     \
#                                 /                      |                      \
#            ① pick 1 ▼          /            ⑩ pick 2 ▼ |                       \ ⑲ pick 3 ▼
#            state=[1]          /             state=[2]  |                        \ state=[3]
#                              /                         |                         \
#            ⑨ pop(1) ▲       /             ⑱ pop(2) ▲  |                          \ ㉗ pop(3) ▲
#            state=[]        /              state=[]     |                           \ state=[]
#                           /                            |                            \
#            [L1: state=[1]]                      [L1: state=[2]]                      [L1: state=[3]]
#             /     |     \                        /     |     \                        /     |     \
#     ② try 1/   ③ ▼|      \ ⑥ ▼          ⑪ ▼    /  ⑫ try 2    \ ⑮ ▼          ⑳ ▼    /   ㉓ ▼ |      \ ㉖ try 3
#     SKIP! /   pick 2      \ pick 3      pick 1/    SKIP!      \ pick 3      pick 1/   pick 2 |       \ SKIP!
#    [1,1] X   ⑤ pop 2▲   ⑧ pop 3▲      ⑬ pop 1▲    [2,2] X   ⑰ pop 3▲      ㉒ pop 1▲  ㉕ pop 2▲      X [3,3]
#               |            |             |                     |             |          |
#            [1, 2]       [1, 3]        [2, 1]                [2, 3]        [3, 1]     [3, 2]
#            ④ SAVE       ⑦ SAVE        ⑫ SAVE                ⑯ SAVE        ㉑ SAVE     ㉔ SAVE
#
# ============================================================================================================
# FINAL STATE WHEN ROOT FINISHES:
#   state   = []                                                  (completely unwound back to empty)
#   choices = [1, 2, 3]                                           (never modified)
#   results = [[1, 2], [1, 3], [2, 1], [2, 3], [3, 1], [3, 2]]    (all 3! / (3 - 2)! = 6 permutations)
# ============================================================================================================


# # Initial Call
# results = []
# backtrack([], [1, 2, 3], k=2, results)
#
# backtrack(state=[], choices=[1, 2, 3], results=[])                              <-- L0
# ├── choice = 1 ──► state becomes [1]
# │   └── backtrack(state=[1], choices=[1, 2, 3], results=[])                     <-- L1
# │       ├── choice = 1 (in [1] ──► blocks)
# │       ├── choice = 2 ──► state becomes [1, 2] ──► backtrack([1, 2], ...)      <-- L2 (SAVES)
# │       │   ◄── pop() -> state is [1]
# │       └── choice = 3 ──► state becomes [1, 3] ──► backtrack([1, 3], ...)      <-- L2 (SAVES)
# │           ◄── pop() -> state is [1]
# │   ◄── pop() -> state is []
# │
# ├── choice = 2 ──► state becomes [2]
# │   └── backtrack(state=[2], choices=[1, 2, 3], results=[[1, 2], [1, 3]])       <-- L1
# │       ├── choice = 1 ──► state becomes [2, 1] ──► backtrack([2, 1], ...)      <-- L2 (SAVES)
# │       │   ◄── pop() -> state is [2]
# │       ├── choice = 2 (in [2] ──► blocks)
# │       └── choice = 3 ──► state becomes [2, 3] ──► backtrack([2, 3], ...)      <-- L2 (SAVES)
# │           ◄── pop() -> state is [2]
# │   ◄── pop() -> state is []
# │
# └── choice = 3 ──► state becomes [3]
#     └── backtrack(state=[3], choices=[1, 2, 3], results=[..., [2, 1], [2, 3]])  <-- L1
#         ├── choice = 1 ──► state becomes [3, 1] ──► backtrack([3, 1], ...)      <-- L2 (SAVES)
#         │   ◄── pop() -> state is [3]
#         ├── choice = 2 ──► state becomes [3, 2] ──► backtrack([3, 2], ...)      <-- L2 (SAVES)
#         │   ◄── pop() -> state is [3]
#         └── choice = 3 (in [3] ──► blocks)
#     ◄── pop() -> state is []


def backtrack(state, choices, k, results):
    if len(state) == k:                    # Base case: path reached length k (2)
        results.append(state.copy())       # .copy() freezes snapshot before pop() empties state
        return

    for choice in choices:                 # Always loops through [1, 2, 3]
        if choice in state:
            continue                       # Blocks duplicates:, [2, 2], [3, 3]

        state.append(choice)                 # 1. CHOOSE
        backtrack(state, choices, k, results)# 2. RECURSE (go deeper)
        state.pop()                          # 3. UNCHOOSE (undo on return)

