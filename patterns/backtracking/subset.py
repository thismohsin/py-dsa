# input: choices = (1, 2, 3)   [n = 3]
# output: [(), (1), (1, 2), (1, 2, 3), (1, 3), (2), (2, 3), (3)]   --> Formula: 2^n = 2^3 = 8 subsets
# ###
# choices     = (1, 2, 3)
# index       =  0  1  2
# state       = []
# results     = []
# is_complete : EVERY NODE IS A VALID SUBSET! (Save at top of backtrack, keep exploring until loop ends)
# ###

# ===========================================================================================================================================================
# 1. EXTRA-WIDE CALL-STACK TREE: choices = (1, 2, 3)
#    • Every [L#] box = ONE actual call to backtrack(start, state)
#    • Every [L#] box IMMEDIATELY saves `results.append(state.copy())` upon entry!
# ===========================================================================================================================================================
#
#                                                                          [L0: ROOT CALL]
#                                                                   backtrack(start=0, state=())
#                                                                   available choices[0:] = (1, 2, 3)
#                                                                   ① SAVE () -> res = [()]
#                                        __________________________________/        |        \__________________________________
#                                       /                                           |                                           \
#                                      /                                            |                                            \
#            ② i=0 (pick 1) ▼         /                   ⑪ i=1 (pick 2) ▼          |         ⑮ i=2 (pick 3) ▼                   \
#              state=(1)             /                      state=(2)               |           state=(3)                         \
#              ⑩ pop(1) ▲           /                       ⑭ pop(2) ▲              |           ⑯ pop(3) ▲                         \
#                                  /                                                |                                              \
#                                 v                                                 v                                               v
#     +-------------------------------------------------------+       +-------------------------------+               +-----------------------+
#     |                     [L1: start=1]                     |       |         [L1: start=2]         |               |      [L1: start=3]    |
#     |             backtrack(start=1, state=(1))             |       |   backtrack(start=2, state=(2)) |               |backtrack(start=3,state=(3))
#     |             available choices[1:] = (2, 3)            |       |   available choices[2:] = (3) |               |available choices[3:] = ()
#     |             ③ SAVE (1) -> res = [(), (1)]             |       |   ⑫ SAVE (2) -> res = [..., (2)]|             |⑰ SAVE (3) -> res = [..., (3)]
#     +-------------------------------------------------------+       +-------------------------------+               +-----------------------+
#               /                                 \                                 |                                               |
#     ④ i=1 (pick 2) ▼                  ⑧ i=2 (pick 3) ▼                  ⑬ i=2 (pick 3) ▼                                 (range(3,3) empty!
#       state=(1, 2)                      state=(1, 3)                      state=(2, 3)                                    returns up ▲)
#       ⑦ pop(2) ▲                        ⑨ pop(3) ▲                        ⑬b pop(3) ▲
#              |                                 |                                 |
#              v                                 v                                 v
#     +---------------------------------+ +---------------------------------+ +---------------------------------+
#     |          [L2: start=2]          | |          [L2: start=3]          | |          [L2: start=3]          |
#     |  backtrack(start=2, state=(1,2))| |  backtrack(start=3, state=(1,3))| |  backtrack(start=3, state=(2,3))|
#     |  available choices[2:] = (3)    | |  available choices[3:] = ()     | |  available choices[3:] = ()     |
#     |  ⑤ SAVE (1,2) -> res=[...,(1,2)]| |  ⑧b SAVE (1,3)->res=[...,(1,3)]| |  ⑬c SAVE (2,3)->res=[...,(2,3)]|
#     +---------------------------------+ +---------------------------------+ +---------------------------------+
#              |                                 |                                 |
#     ⑥ i=2 (pick 3) ▼                   (range(3,3) empty!                (range(3,3) empty!
#       state=(1, 2, 3)                   returns up ▲)                     returns up ▲)
#       ⑥c pop(3) ▲
#              |
#              v
#     +---------------------------------+
#     |          [L3: start=3]          |
#     |backtrack(start=3,state=(1,2,3)) |
#     |available choices[3:] = ()       |
#     |⑥b SAVE (1,2,3) -> res=[...,     |
#     |                       (1,2,3)]  |
#     +---------------------------------+
#              |
#     (range(3,3) empty! returns up ▲)

# ===========================================================================================================================================================
# 2. VERTICAL EXECUTION TRACE
# ===========================================================================================================================================================
#
# START: state = (), results = [], start_index = 0
# ├── SAVE AT ROOT: results.append(()) ──► results = [()]
# │
# ├── 1. CHOOSE 1 (i=0) ──► state = (1), passes start_index = 1
# │   ├── SAVE NODE: results.append((1)) ──► results = [(), (1)]
# │   │
# │   ├── 2. CHOOSE 2 (i=1) ──► state = (1, 2), passes start_index = 2
# │   │   ├── SAVE NODE: results.append((1, 2)) ──► results = [(), (1), (1, 2)]
# │   │   │
# │   │   └── 3. CHOOSE 3 (i=2) ──► state = (1, 2, 3), passes start_index = 3
# │   │       ├── SAVE NODE: results.append((1, 2, 3)) ──► results = [(), (1), (1, 2), (1, 2, 3)]
# │   │       └── (range(3, 3) empty! returns up)
# │   │       ◄── UNCHOOSE (pop 3) ──► state = (1, 2)
# │   │   ◄── UNCHOOSE (pop 2) ──► state = (1)
# │   │
# │   └── 2. CHOOSE 3 (i=2) ──► state = (1, 3), passes start_index = 3
# │       ├── SAVE NODE: results.append((1, 3)) ──► results = [(), (1), (1, 2), (1, 2, 3), (1, 3)]
# │       └── (range(3, 3) empty! returns up)
# │       ◄── UNCHOOSE (pop 3) ──► state = (1)
# │
# ├── ◄── UNCHOOSE (pop 1) ──► state = ()  (Clean slate for next branch!)
# │
# ├── 1. CHOOSE 2 (i=1) ──► state = (2), passes start_index = 2 (NEVER looks back at 1!)
# │   ├── SAVE NODE: results.append((2)) ──► results = [..., (2)]
# │   │
# │   └── 2. CHOOSE 3 (i=2) ──► state = (2, 3), passes start_index = 3
# │       ├── SAVE NODE: results.append((2, 3)) ──► results = [..., (2), (2, 3)]
# │       └── (range(3, 3) empty! returns up)
# │       ◄── UNCHOOSE (pop 3) ──► state = (2)
# │
# ├── ◄── UNCHOOSE (pop 2) ──► state = ()  (Clean slate for next branch!)
# │
# ├── 1. CHOOSE 3 (i=2) ──► state = (3), passes start_index = 3
# │   ├── SAVE NODE: results.append((3)) ──► results = [..., (3)]
# │   └── (range(3, 3) empty! returns up)
# │
# └── ◄── UNCHOOSE (pop 3) ──► state = ()
#
# END: return results ──► [(), (1), (1, 2), (1, 2, 3), (1, 3), (2), (2, 3), (3)]

# ===========================================================================================================================================================
# 3. STATE VISITS & FOR-LOOP TRACE
# ===========================================================================================================================================================
#
# state visits       : () [SAVE!] -> (1) [SAVE!] -> (1, 2) [SAVE!] -> (1, 2, 3) [SAVE!] -> (1, 2) -> (1)
#                                                -> (1, 3) [SAVE!] -> (1) -> ()
#                                 -> (2) [SAVE!] -> (2, 3) [SAVE!] -> (2) -> ()
#                                 -> (3) [SAVE!] -> ()
#
# result condition   : EVERY node saves on entry (no length check!)  --> captures 2^3 = 8 subsets
#
# start              : state = ()  -->  res: [()]  (empty subset saved immediately!)
# for loop (passes i + 1 so choices only move forward):
#     1 explores (2, 3)  -->  state: () -> (1) [SAVE] -> (1, 2) [SAVE] -> (1, 2, 3) [SAVE]  -->  res: [(), (1), (1, 2), (1, 2, 3)]
#                             pop  : (1, 2, 3x) -> (1, 2x) -> (1)
#                        -->  state: (1) -> (1, 3) [SAVE]                                   -->  res: [..., (1, 3)]
#                             pop  : (1, 3x) -> (1x) -> ()                                  (back to empty!)
#
#     2 explores (3)     -->  state: () -> (2) [SAVE] -> (2, 3) [SAVE]                      -->  res: [..., (2), (2, 3)]
#                             pop  : (2, 3x) -> (2x) -> ()                                  (back to empty!)
#
#     3 explores ()      -->  state: () -> (3) [SAVE]                                       -->  res: [..., (3)]
#                             pop  : (3x) -> ()                                             (ends empty!)
#
# final res: [(), (1), (1, 2), (1, 2, 3), (1, 3), (2), (2, 3), (3)]

# ===========================================================================================================================================================
# FINAL STATE WHEN ROOT FINISHES:
#   state   = []                                                         (completely unwound back to empty)
#   choices = (1, 2, 3)                                                  (never modified)
#   results = [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]     (all 2^3 = 8 subsets)
# ===========================================================================================================================================================
def subsets(nums: list[int]) -> list[list[int]]:
    results = []

    def backtrack(start_index: int, state: list[int]) -> None:
#         nums.sort() #for dups
        results.append(state.copy())                   # Save EVERY node (no `if len == k` and NO `return`!)

        for i in range(start_index, len(nums)):        # Move forward only (prevents [2, 1] duplicate subsets)
#             if i > start_index and nums[i] == nums[i - 1]:
#                         continue                               # 2. Skip duplicate choice at the SAME level

            state.append(nums[i])                      # 1. CHOOSE
            backtrack(i + 1, state)                    # 2. RECURSE: pass `i + 1` so next level picks later items
            state.pop()                                # 3. UNCHOOSE (undo on return)

    backtrack(0, [])
    return results

# --- Example Run ---
# subsets([1, 2, 3]) -> [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
