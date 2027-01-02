# input: s = "aab"   [len = 3]
# index:     0 1 2
# output: [["a", "a", "b"], ["aa", "b"]]
# ###
# s           = "aab"
# state       = []   (list of palindrome substrings built so far)
# results     = []
# is_complete : start_index == len(s)  (3 -> we successfully partitioned the entire string -> SAVE!)
# pruning     : not is_palindrome(s[start_index : end + 1]) -> CONTINUE! (skip non-palindrome cuts)
# ###

# ===========================================================================================================================================================
# 1. EXTRA-WIDE CALL-STACK TREE: s = "aab"
#    • Every [L#] box = ONE actual call to backtrack(start, state)
#    • `sub = s[start : end + 1]` = the substring slice tested at each `end` index
# ===========================================================================================================================================================
#
#                                                                          [L0: ROOT CALL]
#                                                                   backtrack(start=0, state=())
#                                                                   remaining string s[0:] = "aab"
#                                        __________________________________/        |        \__________________________________
#                                       /                                           |                                           \
#                                      /                                            |                                            \
#     ① end=0: sub="a" (PAL!) ▼       /                   ⑧ end=1: sub="aa" (PAL!) ▼|         ⑫ end=2: sub="aab" (NOT PAL!)      \
#       state=("a")                  /                      state=("aa")            |           [PRUNED -> CONTINUE!]             \
#       ⑦ pop("a") ▲                /                       ⑪ pop("aa") ▲           |           (no child call made)               \
#                                  /                                                |                                               X
#                                 v                                                 v
#     +-------------------------------------------------------+       +-----------------------------------+
#     |                     [L1: start=1]                     |       |           [L1: start=2]           |
#     |             backtrack(start=1, state=("a"))           |       |   backtrack(start=2, state=("aa"))|
#     |             remaining string s[1:] = "ab"             |       |   remaining string s[2:] = "b"    |
#     +-------------------------------------------------------+       +-----------------------------------+
#               /                                 \                                     |
#     ② end=1: sub="a" (PAL!) ▼         ⑥ end=2: sub="ab" (NOT PAL!)          ⑨ end=2: sub="b" (PAL!) ▼
#       state=("a", "a")                  [PRUNED -> CONTINUE!]                 state=("aa", "b")
#       ⑤ pop("a") ▲                      (no child call made)                  ⑩b pop("b") ▲
#              |                                  X                                     |
#              v                                                                        v
#     +---------------------------------+                                     +-----------------------------------+
#     |          [L2: start=2]          |                                     |        [L2: BASE CASE 2]        |
#     | backtrack(start=2, state=("a","a"))                                   |backtrack(start=3,state=("aa","b"))|
#     | remaining string s[2:] = "b"    |                                     | remaining string s[3:] = ""       |
#     +---------------------------------+                                     +-----------------------------------+
#              |                                                                        |
#     ③ end=2: sub="b" (PAL!) ▼                                               ⑩ start == 3 == len("aab")!
#       state=("a", "a", "b")                                                   SAVE ("aa", "b")!
#       ④b pop("b") ▲                                                           res = [("a","a","b"), ("aa","b")]
#              |                                                                (returns up ▲)
#              v
#     +---------------------------------+
#     |        [L3: BASE CASE 1]        |
#     |backtrack(start=3,state=("a","a","b"))
#     | remaining string s[3:] = ""     |
#     +---------------------------------+
#              |
#     ④ start == 3 == len("aab")!
#       SAVE ("a", "a", "b")!
#       res = [("a", "a", "b")]
#       (returns up ▲)

# ===========================================================================================================================================================
# 2. VERTICAL EXECUTION TRACE
# ===========================================================================================================================================================
#
# START: state = (), results = [], start_index = 0
# │
# ├── 1. CUT end=0 -> sub = "a" (is_palindrome == True!) ──► state = ("a"), passes start_index = 1
# │   │
# │   ├── 2. CUT end=1 -> sub = "a" (is_palindrome == True!) ──► state = ("a", "a"), passes start_index = 2
# │   │   │
# │   │   └── 3. CUT end=2 -> sub = "b" (is_palindrome == True!) ──► state = ("a", "a", "b"), passes start_index = 3
# │   │       └── BASE CASE HIT (start_index == 3 == len(s)): results.append(["a", "a", "b"])
# │   │       ◄── UNCHOOSE (pop "b") ──► state = ("a", "a")
# │   │   ◄── UNCHOOSE (pop "a") ──► state = ("a")
# │   │
# │   └── 2. CUT end=2 -> sub = "ab" (is_palindrome == False!) ──► [PRUNED -> CONTINUE!] (skips "ab")
# │
# ├── ◄── UNCHOOSE (pop "a") ──► state = ()  (Clean slate for next root cut!)
# │
# ├── 1. CUT end=1 -> sub = "aa" (is_palindrome == True!) ──► state = ("aa"), passes start_index = 2
# │   │
# │   └── 2. CUT end=2 -> sub = "b" (is_palindrome == True!) ──► state = ("aa", "b"), passes start_index = 3
# │       └── BASE CASE HIT (start_index == 3 == len(s)): results.append(["aa", "b"])
# │       ◄── UNCHOOSE (pop "b") ──► state = ("aa")
# │
# ├── ◄── UNCHOOSE (pop "aa") ──► state = ()  (Clean slate!)
# │
# └── 1. CUT end=2 -> sub = "aab" (is_palindrome == False!) ──► [PRUNED -> CONTINUE!] (skips "aab")
#
# END: return results ──► [["a", "a", "b"], ["aa", "b"]]

# ===========================================================================================================================================================
# 3. STATE VISITS & FOR-LOOP TRACE
# ===========================================================================================================================================================
#
# state visits       : () -> ("a") -> ("a", "a") -> ("a", "a", "b") [start==3 SAVE!] -> ("a", "a") -> ("a")
#                                  -> [sub="ab" NOT PAL -> SKIP!] -> ()
#                         -> ("aa") -> ("aa", "b") [start==3 SAVE!] -> ("aa") -> ()
#                         -> [sub="aab" NOT PAL -> SKIP!]
#
# result condition   : start_index == len(s) (3)  --> captures ["a", "a", "b"] and ["aa", "b"]
#
# start              : state = (), start_index = 0
# for loop (`end` slices s[start : end + 1]; passes `end + 1` to recurse):
#     end=0 ("a")  explores "ab"  -->  state: () -> ("a") -> ("a","a") -> ("a","a","b")  -->  res: [["a","a","b"]]
#                                      pop  : ("a","a","bx") -> ("a","ax") -> ("a")
#                                      end=2 ("ab"): NOT palindrome -> CONTINUE!
#                                      pop  : ("ax") -> ()                               (back to empty!)
#
#     end=1 ("aa") explores "b"   -->  state: () -> ("aa") -> ("aa","b")                 -->  res: [["a","a","b"], ["aa","b"]]
#                                      pop  : ("aa","bx") -> ("aax") -> ()               (back to empty!)
#
#     end=2 ("aab") pruned        -->  NOT palindrome -> CONTINUE!
#
# final res: [["a", "a", "b"], ["aa", "b"]]

def partition(s: str) -> list[list[str]]:
    results = []

    def is_palindrome(sub: str) -> bool:
        return sub == sub[::-1]

    def backtrack(start_index: int, state: list[str]) -> None:
        if start_index == len(s):                            # Base case: reached the end of string s
            results.append(state.copy())
            return

        for end in range(start_index, len(s)):               # Try every possible cut point `end`
            sub = s[start_index : end + 1]
            if not is_palindrome(sub):                       # Prune: only recurse if current slice is a palindrome
                continue

            state.append(sub)                                # 1. CHOOSE: keep this palindrome slice
            backtrack(end + 1, state)                        # 2. RECURSE: partition remaining string from `end + 1`
            state.pop()                                      # 3. UNCHOOSE: undo slice on return

    backtrack(0, [])
    return results
