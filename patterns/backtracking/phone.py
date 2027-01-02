# input: digits = "23"   [len = 2]
# KEYPAD: "2" -> "abc", "3" -> "def"
# output: ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]   --> Formula: 3 * 3 = 9 combinations
# ###
# digits      = "23"
# index       =  01
# state       = []   (list of chars, joined into string at base case)
# results     = []
# is_complete : index == len(digits) (2 -> all digits mapped -> SAVE!)
# pruning     : NONE! (Every letter on every digit is valid)
# ###

#
# digits = "234"
# KEYPAD = {"2": "abc", "3": "def", "4": "ghi"} 3 x 3 x3 = 27 combination of 3 lenghth

# abc
# -
#  def
#  -
#   ghi
#   ----
#  [adg adh adi | aeg aef aei | afg afh afi] 9
#  [bdg bdh bdi | beg bef bei | bfg bfh bfi] 9
#  [cdg cdh cdi | ceg cef cei | cfg cfh cfi] 9

#
# idx 0 -> digits[0] = "2" -> KEYPAD["2"] = "abc"
# for letter in "abc":
#     ├── handle 'a' -> state = ['a']
#     │   └── idx 1 -> digits[1] = "3" -> KEYPAD["3"] = "def"
#     │       for letter in "def":
#     │           ├── handle 'd' -> state = ['a', 'd']
#     │           │   └── idx 2 -> digits[2] = "4" -> KEYPAD["4"] = "ghi"
#     │           │       for letter in "ghi":
#     │           │           ├── handle 'g' -> state = ['a', 'd', 'g'] -> idx 3 == len("234") -> SAVE "adg" -> pop 'g'
#     │           │           ├── handle 'h' -> state = ['a', 'd', 'h'] -> idx 3 == len("234") -> SAVE "adh" -> pop 'h'
#     │           │           └── handle 'i' -> state = ['a', 'd', 'i'] -> idx 3 == len("234") -> SAVE "adi" -> pop 'i'
#     │           │   ◄── pop 'd' -> state = ['a']
#     │           │
#     │           ├── handle 'e' -> state = ['a', 'e']
#     │           │   └── idx 2 -> digits[2] = "4" -> loops "ghi" -> SAVES "aeg", "aeh", "aei"
#     │           │   ◄── pop 'e' -> state = ['a']
#     │           │
#     │           └── handle 'f' -> state = ['a', 'f']
#     │               └── idx 2 -> digits[2] = "4" -> loops "ghi" -> SAVES "afg", "afh", "afi"
#     │               ◄── pop 'f' -> state = ['a']
#     │   ◄── pop 'a' -> state = []  (Clean slate for 'b'!)
#     │
#     ├── handle 'b' -> state = ['b'] -> explores "def" x "ghi" -> SAVES 9 strings ("bdg" ... "bfi") -> pop 'b'
#     │
#     └── handle 'c' -> state = ['c'] -> explores "def" x "ghi" -> SAVES 9 strings ("cdg" ... "cfi") -> pop 'c'


# =========================================================================================================================================================================
# EXTRA-WIDE CALL-STACK TREE: digits = "234"  |  KEYPAD = {"2": "abc", "3": "def", "4": "ghi"}
#   index:                             0 1 2
#   • Every [L#] box = ONE actual call to backtrack(index, state)
#   • Level 0 (idx=0) loops "abc"  -->  Level 1 (idx=1) loops "def"  -->  Level 2 (idx=2) loops "ghi"  -->  Level 3 (idx=3) SAVES!
# =========================================================================================================================================================================
#
#                                                                          [L0: ROOT CALL (idx=0)]
#                                                                       backtrack(index=0, state=())
#                                                                       digit = digits[0] = "2" -> "abc"
#                                        _________________________________/         |         \_________________________________
#                                       /                                           |                                           \
#                                      /                                            |                                            \
#            ① ch="a" ▼               /                   ⑯ ch="b" ▼                |         ⑰ ch="c" ▼                          \
#              state=("a")           /                      state=("b")             |           state=("c")                        \
#              ⑮ pop("a") ▲         /                       pop("b") ▲              |           pop("c") ▲                          \
#                                  v                                                v                                               v
#     +-------------------------------------------------------+       +-------------------------------+               +-------------------------------+
#     |                     [L1: idx=1]                       |       |         [L1: idx=1]           |               |         [L1: idx=1]           |
#     |             backtrack(index=1, state=("a"))           |       | backtrack(index=1, state=("b"))               | backtrack(index=1, state=("c"))
#     |             digit = digits[1] = "3" -> "def"          |       | digit = digits[1] = "3" -> "def"              | digit = digits[1] = "3" -> "def"
#     +-------------------------------------------------------+       +-------------------------------+               +-------------------------------+
#               /                         |                \                        |                                               |
#     ② ch="d" ▼                ⑩ ch="e" ▼            ⑫ ch="f" ▼         (Mirrors 'a' -> 9 leaves:                     (Mirrors 'a' -> 9 leaves:
#       state=("a","d")           state=("a","e")       state=("a","f")    "bdg","bdh","bdi",                              "cdg","cdh","cdi",
#       ⑨ pop("d") ▲              ⑪ pop("e") ▲          ⑬ pop("f") ▲       "beg","beh","bei",                              "ceg","ceh","cei",
#              |                         |                     |           "bfg","bfh","bfi")                              "cfg","cfh","cfi")
#              v                         v                     v
#     +-----------------------+ +-----------------------+ +-----------------------+
#     |      [L2: idx=2]      | |      [L2: idx=2]      | |      [L2: idx=2]      |
#     | backtrack(2, ("a","d"))| | backtrack(2, ("a","e"))| | backtrack(2, ("a","f"))|
#     | digit="4" -> "ghi"    | | digit="4" -> "ghi"    | | digit="4" -> "ghi"    |
#     +-----------------------+ +-----------------------+ +-----------------------+
#       /         |         \              |                         |
#   ③"g"▼     ⑤"h"▼     ⑦"i"▼       (Loops "g","h","i" ->     (Loops "g","h","i" ->
# ("a","d","g")("a","d","h")("a","d","i") SAVES "aeg","aeh","aei")  SAVES "afg","afh","afi")
#   ④pop ▲    ⑥pop ▲    ⑧pop ▲
#     |         |         |
#     v         v         v
# +-------+ +-------+ +-------+
# |[L3:3] | |[L3:3] | |[L3:3] |
# |idx==3!| |idx==3!| |idx==3!|
# |SAVE   | |SAVE   | |SAVE   |
# |"adg" ▲| |"adh" ▲| |"adi" ▲|
# +-------+ +-------+ +-------+


# input: digits = "23"   [len = 2]
# KEYPAD: "2" -> "abc", "3" -> "def"
# output: ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]   --> Formula: 3 * 3 = 9 combinations
# ###
# digits      = "23"
# index       =  01
# state       = []   (list of chars, joined into string at base case)
# results     = []
# is_complete : index == len(digits) (2 -> all digits mapped -> SAVE!)
# pruning     : NONE! (Every letter on every digit is valid)
# ###

# ===========================================================================================================================================================
# 1. EXTRA-WIDE CALL-STACK TREE: digits = "23"
#    • Every [L#] box = ONE actual call to backtrack(index, state)
#    • Level 0 (index=0) loops over KEYPAD["2"] = "abc"
#    • Level 1 (index=1) loops over KEYPAD["3"] = "def"
# ===========================================================================================================================================================
#
#                                                                          [L0: ROOT CALL]
#                                                                    backtrack(index=0, state=())
#                                                                 current digit = digits[0] = "2"
#                                                                 available choices = KEYPAD["2"] = ("a", "b", "c")
#                                        _________________________________/         |         \_________________________________
#                                       /                                           |                                           \
#                                      /                                            |                                            \
#            ① ch="a" ▼               /                   ⑧ ch="b" ▼                |         ⑮ ch="c" ▼                          \
#              state=("a")           /                      state=("b")             |           state=("c")                        \
#              ⑦ pop("a") ▲         /                       ⑭ pop("b") ▲            |           ㉑ pop("c") ▲                       \
#                                  v                                                v                                               v
#     +---------------------------------------+                       +---------------------------------------+       +---------------------------------------+
#     |             [L1: index=1]             |                       |             [L1: index=1]             |       |             [L1: index=1]             |
#     |      backtrack(index=1, state=("a"))  |                       |      backtrack(index=1, state=("b"))  |       |      backtrack(index=1, state=("c"))  |
#     |      digit = digits[1] = "3"          |                       |      digit = digits[1] = "3"          |       |      digit = digits[1] = "3"          |
#     |      choices = KEYPAD["3"] = ("d","e","f")                    |      choices = KEYPAD["3"] = ("d","e","f")    |      choices = KEYPAD["3"] = ("d","e","f")
#     +---------------------------------------+                       +---------------------------------------+       +---------------------------------------+
#          /             |             \                                   /             |             \                   /             |             \
#     ② ch="d"▼     ④ ch="e"▼     ⑥ ch="f"▼                           ⑨ ch="d"▼     ⑪ ch="e"▼     ⑬ ch="f"▼           ⑯ ch="d"▼     ⑱ ch="e"▼     ⑳ ch="f"▼
#     state=("a","d") state=("a","e") state=("a","f")                 state=("b","d") state=("b","e") state=("b","f") state=("c","d") state=("c","e") state=("c","f")
#     ③ SAVE "ad" ▲ ⑤ SAVE "ae" ▲ ⑦a SAVE "af"▲                       ⑩ SAVE "bd" ▲ ⑫ SAVE "be" ▲ ⑭a SAVE "bf"▲       ⑰ SAVE "cd" ▲ ⑲ SAVE "ce" ▲ ㉑a SAVE "cf"▲
#        |             |             |                                   |             |             |                   |             |             |
#        v             v             v                                   v             v             v                   v             v             v
#     [L2:idx=2]    [L2:idx=2]    [L2:idx=2]                          [L2:idx=2]    [L2:idx=2]    [L2:idx=2]          [L2:idx=2]    [L2:idx=2]    [L2:idx=2]
#     BASE CASE!    BASE CASE!    BASE CASE!                          BASE CASE!    BASE CASE!    BASE CASE!          BASE CASE!    BASE CASE!    BASE CASE!
#     (pops "d")    (pops "e")    (pops "f")                          (pops "d")    (pops "e")    (pops "f")          (pops "d")    (pops "e")    (pops "f")

# ===========================================================================================================================================================
# 2. VERTICAL EXECUTION TRACE
# ===========================================================================================================================================================
#
# START: state = (), index = 0, results = []
# │
# ├── 1. CHOOSE "a" from KEYPAD["2"] ──► state = ("a"), passes index = 1
# │   ├── 2. CHOOSE "d" from KEYPAD["3"] ──► state = ("a", "d"), passes index = 2
# │   │   └── BASE CASE HIT (index == 2 == len("23")): results.append("ad")
# │   │   ◄── UNCHOOSE (pop "d") ──► state = ("a")
# │   ├── 2. CHOOSE "e" from KEYPAD["3"] ──► state = ("a", "e"), passes index = 2
# │   │   └── BASE CASE HIT (index == 2): results.append("ae")
# │   │   ◄── UNCHOOSE (pop "e") ──► state = ("a")
# │   └── 2. CHOOSE "f" from KEYPAD["3"] ──► state = ("a", "f"), passes index = 2
# │       └── BASE CASE HIT (index == 2): results.append("af")
# │       ◄── UNCHOOSE (pop "f") ──► state = ("a")
# │
# ├── ◄── UNCHOOSE (pop "a") ──► state = ()  (Clean slate for next letter on "2"!)
# │
# ├── 1. CHOOSE "b" from KEYPAD["2"] ──► state = ("b"), passes index = 1
# │   ├── 2. CHOOSE "d" ──► ("b", "d") ──► BASE CASE: results.append("bd") ──► pop "d" -> ("b")
# │   ├── 2. CHOOSE "e" ──► ("b", "e") ──► BASE CASE: results.append("be") ──► pop "e" -> ("b")
# │   └── 2. CHOOSE "f" ──► ("b", "f") ──► BASE CASE: results.append("bf") ──► pop "f" -> ("b")
# │
# ├── ◄── UNCHOOSE (pop "b") ──► state = ()  (Clean slate!)
# │
# ├── 1. CHOOSE "c" from KEYPAD["2"] ──► state = ("c"), passes index = 1
# │   ├── 2. CHOOSE "d" ──► ("c", "d") ──► BASE CASE: results.append("cd") ──► pop "d" -> ("c")
# │   ├── 2. CHOOSE "e" ──► ("c", "e") ──► BASE CASE: results.append("ce") ──► pop "e" -> ("c")
# │   └── 2. CHOOSE "f" ──► ("c", "f") ──► BASE CASE: results.append("cf") ──► pop "f" -> ("c")
# │
# └── ◄── UNCHOOSE (pop "c") ──► state = ()
#
# END: return results ──► ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]

# ===========================================================================================================================================================
# 3. STATE VISITS & FOR-LOOP TRACE
# ===========================================================================================================================================================
#
# state visits       : () -> ("a") -> ("a","d") [SAVE] -> ("a") -> ("a","e") [SAVE] -> ("a") -> ("a","f") [SAVE] -> ("a") -> ()
#                         -> ("b") -> ("b","d") [SAVE] -> ("b") -> ("b","e") [SAVE] -> ("b") -> ("b","f") [SAVE] -> ("b") -> ()
#                         -> ("c") -> ("c","d") [SAVE] -> ("c") -> ("c","e") [SAVE] -> ("c") -> ("c","f") [SAVE] -> ("c") -> ()
#
# result condition   : index == len(digits) (2)  --> captures all 9 combinations
#
# start              : state = (), index = 0
# for loop (each level looks up its own letter pool via KEYPAD[digits[index]]):
#     "a" explores "def"  -->  ("a","d") [SAVE], ("a","e") [SAVE], ("a","f") [SAVE]  -->  pops back to ()
#     "b" explores "def"  -->  ("b","d") [SAVE], ("b","e") [SAVE], ("b","f") [SAVE]  -->  pops back to ()
#     "c" explores "def"  -->  ("c","d") [SAVE], ("c","e") [SAVE], ("c","f") [SAVE]  -->  pops back to ()
#
# final res: ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]

def letterCombinations(digits: str) -> list[str]:
    if not digits:                                           # Edge case: empty input "" must return [] (not [""])
        return []

    KEYPAD = {
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
    }
    results = []

    def backtrack(index: int, state: list[str]) -> None:
        if index == len(digits):                             # Base case: picked 1 letter for every digit
            results.append("".join(state))
            return

        current_digit = digits[index]
        for letter in KEYPAD[current_digit]:                 # Loop through letters mapped to digits[index]
            state.append(letter)                             # 1. CHOOSE
            backtrack(index + 1, state)                      # 2. RECURSE: move to next digit (`index + 1`)
            state.pop()                                      # 3. UNCHOOSE

    backtrack(0, [])
    return results
