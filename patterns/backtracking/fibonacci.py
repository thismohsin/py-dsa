# input: n = 4
# output: 3   --> Formula: F(n) = F(n - 1) + F(n - 2), with F(0) = 0, F(1) = 1
#                 Sequence: F(0)=0, F(1)=1, F(2)=1, F(3)=2, F(4)=3
# ###
# n = 4
# base_cases : n == 0 -> returns 0 | n == 1 -> returns 1
# branch_1   : left  call = fib(n - 1)
# branch_2   : right call = fib(n - 2)
# combine    : left_val + right_val
# ###

# START: call fib(4)
# │
# ├── 1. BRANCH LEFT: fib(3) ──► (n=4 - 1)
# │   │
# │   ├── 1. BRANCH LEFT: fib(2) ──► (n=3 - 1)
# │   │   │
# │   │   ├── 1. BRANCH LEFT: fib(1) ──► (n=2 - 1)
# │   │   │   └── BASE CASE HIT (n == 1):
# │   │   │       return 1 to parent fib(2)
# │   │   │
# │   │   ├── 2. BRANCH RIGHT: fib(0) ──► (n=2 - 2)
# │   │   │   └── BASE CASE HIT (n == 0):
# │   │   │       return 0 to parent fib(2)
# │   │   │
# │   │   └── ◄── 3. COMBINE AT fib(2): 1 + 0 = 1 ──► return 1 to parent fib(3)
# │   │
# │   ├── 2. BRANCH RIGHT: fib(1) ──► (n=3 - 2)
# │   │   └── BASE CASE HIT (n == 1):
# │   │       return 1 to parent fib(3)
# │   │
# │   └── ◄── 3. COMBINE AT fib(3): 1 + 1 = 2 ──► return 2 to parent fib(4)
# │
# ├── 2. BRANCH RIGHT: fib(2) ──► (n=4 - 2)  (Recomputes fib(2) from scratch — NO memo!)
# │   │
# │   ├── 1. BRANCH LEFT: fib(1) ──► (n=2 - 1)
# │   │   └── BASE CASE HIT (n == 1):
# │   │       return 1 to parent fib(2)
# │   │
# │   ├── 2. BRANCH RIGHT: fib(0) ──► (n=2 - 2)
# │   │   └── BASE CASE HIT (n == 0):
# │   │       return 0 to parent fib(2)
# │   │
# │   └── ◄── 3. COMBINE AT fib(2): 1 + 0 = 1 ──► return 1 to parent fib(4)
# │
# └── ◄── 3. COMBINE AT fib(4): 2 + 1 = 3
#
# END: return 3

# call stack visits  : fib(4) -> fib(3) -> fib(2) -> fib(1) [ret 1]
#                                                 -> fib(0) [ret 0] -> [fib(2) ret 1]
#                                        -> fib(1) [ret 1] -> [fib(3) ret 2]
#                              -> fib(2) -> fib(1) [ret 1]
#                                        -> fib(0) [ret 0] -> [fib(2) ret 1]
#                      -> [fib(4) ret 3]
# leaf return values : 1 + 0 + 1 + 1 + 0  --> sums to 3 across 5 base-case hits!
#
# start              : fib(4)
# binary split (left-first depth-first traversal):
#     fib(4) splits into fib(3) + fib(2)
#         fib(3) splits into fib(2) + fib(1)
#             fib(2) splits into fib(1) + fib(0)  -->  1 + 0 = 1
#             fib(1) hits base case               -->  1
#             fib(3) combines                     -->  1 + 1 = 2
#         fib(2) splits into fib(1) + fib(0)      -->  1 + 0 = 1  (duplicate work!)
#     fib(4) combines                             -->  2 + 1 = 3
#
# final res: 3

#                                          [L0: ROOT CALL]
#                                              fib(4)
#                                        /                \
#                                       /                  \
#         ① left: n-1 ▼                /                    \ ⑨ right: n-2 ▼
#            call fib(3)              /                      \   call fib(2)
#                                    /                        \
#         ⑧ return 2 ▲              /                          \ ⑭ return 1 ▲
#                                  /                            \
#                         [L1: LEFT SUBTREE]              [L1: RIGHT SUBTREE]
#                              fib(3)                          fib(2)
#                           /          \                    /          \
#                          /            \                  /            \
#          ② left ▼       /              \ ⑥ right ▼      /              \ ⑫ right ▼
#          fib(2)        /                \ fib(1)       / ⑩ left ▼       \ fib(0)
#                       /                  \            /  fib(1)          \
#          ⑤ ret 1 ▲   /                    \ ⑦ ret 1 ▲/                    \ ⑬ ret 0 ▲
#                     /                      \        / ⑪ ret 1 ▲            \
#              [L2: INTERNAL]            [L2: LEAF]  [L2: LEAF]          [L2: LEAF]
#                 fib(2)                   fib(1)      fib(1)              fib(0)
#               /        \                    |           |                   |
#              /          \              BASE CASE!  BASE CASE!          BASE CASE!
#   ③ left ▼  /            \ ④ right ▼    return 1    return 1            return 0
#   fib(1)   /              \ fib(0)
#           /                \
#      [L3: LEAF]        [L3: LEAF]
#        fib(1)            fib(0)
#          |                 |
#     BASE CASE!        BASE CASE!
#      return 1          return 0
#
# ========================================================================================
# FINAL STATE WHEN ROOT FINISHES:
#   total_calls = 9                          (1 root + 4 internal + 4 leaves; O(2^n) growth)
#   max_depth   = 4                          (call stack height = n; O(n) auxiliary space)
#   result      = 3                          (F(4) = 3, built strictly from 1s and 0s)
# ========================================================================================

def fib(n: int) -> int:
    if n == 0:                                               # Base case 1: F(0) = 0
        return 0
    if n == 1:                                               # Base case 2: F(1) = 1
        return 1

    left = fib(n - 1)                                        # 1. RECURSE LEFT:  solve F(n - 1)
    right = fib(n - 2)                                       # 2. RECURSE RIGHT: solve F(n - 2)
    return left + right                                      # 3. COMBINE:       sum both subproblems

# --- Example Run ---
result = fib(n=4)
# Output: 3
