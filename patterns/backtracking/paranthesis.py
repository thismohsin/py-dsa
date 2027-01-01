# input: n = 2   (2 pairs of parentheses -> final string length = 2 * n = 4)
# output: ["(())", "()()"]
# ###
# n           = 2
# state       = []   (list of chars, joined into string at base case)
# results     = []
# is_complete : len(state) == 2 * n  (all 4 brackets placed -> SAVE!)
# pruning     : 1) open_count < n           -> allowed to add "("
#               2) close_count < open_count -> allowed to add ")" (blocks invalid "))" or ")(")
# ###

# ===========================================================================================================================================================
# 1. EXTRA-WIDE CALL-STACK TREE: n = 2
#    • Every [L#] box = ONE actual call to backtrack(open_count, close_count, state)
#    • Left branch = try adding "(" (if open < 2)  |  Right branch = try adding ")" (if close < open)
# ===========================================================================================================================================================
#
#                                                                          [L0: ROOT CALL]
#                                                                 backtrack(open=0, close=0, state="")
#                                                           ______________/                  \______________
#                                                          /                                                \
#                               ① open=0 < 2 ▼            /                                                  \  ⑩ close=0 < open=0?
#                                 add "("                /                                                    \   FALSE! [PRUNED]
#                                 state="("             /                                                      \  (cannot start with ")")
#                               ⑨ pop("(") ▲           /                                                        X
#                                 state=""            /
#                                                    v
#                                      +---------------------------+
#                                      |       [L1: state="("]     |
#                                      | backtrack(open=1,close=0) |
#                                      +---------------------------+
#                                      /                           \
#                       ② open=1 < 2 ▼/                             \ ⑥ close=0 < open=1 ▼
#                         add "("    /                               \  add ")"
#                         state="(("/                                 \ state="()"
#                       ⑤ pop("(") ▲/                                   \ ⑨b pop(")") ▲
#                                  v                                     v
#                    +---------------------------+         +---------------------------+
#                    |      [L2: state="(("]     |         |      [L2: state="()"]     |
#                    | backtrack(open=2,close=0) |         | backtrack(open=1,close=1) |
#                    +---------------------------+         +---------------------------+
#                    /                           \         /                           \
#     open=2 < 2?   /              ③ close=0 < 2 ▼        / ⑦ open=1 < 2 ▼              \ close=1 < open=1?
#     FALSE! [PRUNED]                add ")"             /    add "("                    \ FALSE! [PRUNED]
#           X                        state="(()"        /     state="()("                 \ (cannot make "())")
#                                  ④b pop(")") ▲       /      ⑧b pop("(") ▲                X
#                                         |           v
#                                         v  +---------------------------+
#                        +------------------+ |     [L3: state="()("]     |
#                        |  [L3: state="(()"] | backtrack(open=2,close=1) |
#                        |backtrack(op=2,cl=1)| +---------------------------+
#                        +------------------+ /                           \
#                        /                  \  open=2 < 2?                 \ ⑧ close=1 < 2 ▼
#         open=2 < 2?   /     ④ close=1 < 2 ▼  FALSE! [PRUNED]              \  add ")"
#         FALSE!        /       add ")"              X                       \ state="()()"
#              X       /        state="(())"                                  \ ⑧a pop(")") ▲
#                     v                                                        v
#          +-----------------------+                                +-----------------------+
#          |   [L4: BASE CASE 1]   |                                |   [L4: BASE CASE 2]   |
#          |   state = "(())"      |                                |   state = "()()"      |
#          |   len == 4 -> SAVE!   |                                |   len == 4 -> SAVE!   |
#          |   res = ["(())"]      |                                | res = ["(())","()()"] |
#          +-----------------------+                                +-----------------------+

# ===========================================================================================================================================================
# 2. VERTICAL EXECUTION TRACE
# ===========================================================================================================================================================
#
# START: state = [], open = 0, close = 0, results = []
# │
# ├── 1. ADD "(" (open 0 < 2) ──► state = ["("], open = 1, close = 0
# │   │
# │   ├── 2. ADD "(" (open 1 < 2) ──► state = ["(", "("], open = 2, close = 0
# │   │   ├── (cannot add "(": open == 2)
# │   │   └── 3. ADD ")" (close 0 < open 2) ──► state = ["(", "(", ")"], open = 2, close = 1
# │   │       ├── (cannot add "(": open == 2)
# │   │       └── 4. ADD ")" (close 1 < open 2) ──► state = ["(", "(", ")", ")"], open = 2, close = 2
# │   │           └── BASE CASE HIT (len == 4): results.append("(())") ──► results = ["(())"]
# │   │           ◄── UNCHOOSE (pop ")") ──► state = ["(", "(", ")"]
# │   │       ◄── UNCHOOSE (pop ")") ──► state = ["(", "("]
# │   │   ◄── UNCHOOSE (pop "(") ──► state = ["("]
# │   │
# │   └── 2. ADD ")" (close 0 < open 1) ──► state = ["(", ")"], open = 1, close = 1
# │       ├── 3. ADD "(" (open 1 < 2) ──► state = ["(", ")", "("], open = 2, close = 1
# │       │   ├── (cannot add "(": open == 2)
# │       │   └── 4. ADD ")" (close 1 < open 2) ──► state = ["(", ")", "(", ")"], open = 2, close = 2
# │       │       └── BASE CASE HIT (len == 4): results.append("()()") ──► results = ["(())", "()()"]
# │       │       ◄── UNCHOOSE (pop ")") ──► state = ["(", ")", "("]
# │       │   ◄── UNCHOOSE (pop "(") ──► state = ["(", ")"]
# │       └── (cannot add ")": close 1 is NOT < open 1 -> blocks "())")
# │       ◄── UNCHOOSE (pop ")") ──► state = ["("]
# │
# ├── ◄── UNCHOOSE (pop "(") ──► state = []  (Clean slate!)
# │
# └── (cannot add ")" at root: close 0 is NOT < open 0 -> blocks ")(")
#
# END: return results ──► ["(())", "()()"]

# ===========================================================================================================================================================
# 3. STATE VISITS & BRANCH TRACE
# ===========================================================================================================================================================
#
# state visits       : "" -> "(" -> "((" -> "(()" -> "(())" [len==4 SAVE!] -> "(()" -> "((" -> "("
#                         -> "()" -> "()(" -> "()()" [len==4 SAVE!] -> "()(" -> "()" -> "(" -> ""
#
# result condition   : len(state) == 2 * n (4)  --> captures "(())" and "()()"
#
# start              : state = [], open = 0, close = 0
# binary choices (no array loop — two `if` branches):
#     "(" branch (open < 2)   -->  state: "" -> "(" -> "((" -> "(()" -> "(())"   -->  res: ["(())"]
#                                  pop  : ")" -> ")" -> "(" -> back to "("
#     ")" branch (close < op) -->  state: "(" -> "()" -> "()(" -> "()()"         -->  res: ["(())", "()()"]
#                                  pop  : ")" -> "(" -> ")" -> "(" -> back to ""
#
# final res: ["(())", "()()"]
def generateParenthesis(n: int) -> list[str]:
    results = []

    def backtrack(open_count: int, close_count: int, state: list[str]) -> None:
        if len(state) == 2 * n:                              # Base case: all n pairs placed
            results.append("".join(state))                   # Freeze snapshot into string before pop()
            return

        if open_count < n:                                   # Choice 1: Add "("
            state.append("(")                                # 1. CHOOSE
            backtrack(open_count + 1, close_count, state)    # 2. RECURSE
            state.pop()                                      # 3. UNCHOOSE

        if close_count < open_count:                         # Choice 2: Add ")"
            state.append(")")                                # 1. CHOOSE
            backtrack(open_count, close_count + 1, state)    # 2. RECURSE
            state.pop()                                      # 3. UNCHOOSE

    backtrack(0, 0, [])                                      # Initialized right at the root call!
    return results

