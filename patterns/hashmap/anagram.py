# ================================================================================
#  INPUT: strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
# ================================================================================
#
#  1. HOW ONE WORD TRANSFORMS INTO A DICTIONARY KEY
#     "eat" ──sorted()──> ['a', 'e', 't'] ──tuple()──> ('a', 'e', 't')
#                              (list)                       (key)
#                         *Mutable: can't hash*       *Immutable: hashable!*
#  OUTPUT:
#          ──> [ ["eat", "tea", "ate"], ["tan", "nat"], ["bat"] ]
#
# --------------------------------------------------------------------------------
#  2. STEP-BY-STEP INTERNAL STATE OF `groups` (defaultdict(list))
#
#  Step | Word  | Key (`tuple`)     | Key Exists? | Internal `groups` Dictionary State
#  -----|-------|-------------------|-------------|-----------------------------------
#   0   | —     | —                 | —           | {}  (Empty)
#  -----|-------|-------------------|-------------|-----------------------------------
#   1   | "eat" | ('a', 'e', 't')   | NO  (New!)  | {
#
#       |       |                   | Create []   |   ('a','e','t'): ["eat"]
#       |       |                   | & append    | }
#  -----|-------|-------------------|-------------|-----------------------------------
#   2   | "tea" | ('a', 'e', 't')   | YES (Hit!)  | {
#
#       |       |                   | Append to   |   ('a','e','t'): ["eat", "tea"]
#       |       |                   | existing [] | }
#  -----|-------|-------------------|-------------|-----------------------------------
#   3   | "tan" | ('a', 'n', 't')   | NO  (New!)  | {
#
#       |       |                   | Create []   |   ('a','e','t'): ["eat", "tea"],
#       |       |                   | & append    |   ('a','n','t'): ["tan"]
#       |       |                   |             | }
#  -----|-------|-------------------|-------------|-----------------------------------
#   4   | "ate" | ('a', 'e', 't')   | YES (Hit!)  | {
#
#       |       |                   | Append to   |   ('a','e','t'): ["eat", "tea", "ate"],
#       |       |                   | existing [] |   ('a','n','t'): ["tan"]
#       |       |                   |             | }
#  -----|-------|-------------------|-------------|-----------------------------------
#   5   | "nat" | ('a', 'n', 't')   | YES (Hit!)  | {
#
#       |       |                   | Append to   |   ('a','e','t'): ["eat", "tea", "ate"],
#       |       |                   | existing [] |   ('a','n','t'): ["tan", "nat"]
#       |       |                   |             | }
#  -----|-------|-------------------|-------------|-----------------------------------
#   6   | "bat" | ('a', 'b', 't')   | NO  (New!)  | {
#
#       |       |                   | Create []   |   ('a','e','t'): ["eat", "tea", "ate"],
#       |       |                   | & append    |   ('a','n','t'): ["tan", "nat"],
#       |       |                   |             |   ('a','b','t'): ["bat"]
#       |       |                   |             | }
#
# ================================================================================
#  OUTPUT: list(groups.values())
#          ──> [ ["eat", "tea", "ate"], ["tan", "nat"], ["bat"] ]
# ================================================================================
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

groups = defaultdict(list)

for word in strs:

    # Sort each word.
    sorted_word = sorted(word)

    # Convert list to tuple.
    key = tuple(sorted_word)

    # Add original word to the matching group.
    groups[key].append(word)

    print("Word:", word)
    print("Sorted:", sorted_word)
    print("Key:", key)
    print("Groups:", dict(groups))
    print("----------------")

# Example:
#
# Word: eat
# Sorted: ['a', 'e', 't']
# Key: ('a', 'e', 't')
# Groups: {('a', 'e', 't'): ['eat']}
#
# Word: tea
# Sorted: ['a', 'e', 't']
# Key: ('a', 'e', 't')
# Groups: {('a', 'e', 't'): ['eat', 'tea']}
#
# Word: tan
# Sorted: ['a', 'n', 't']
# Key: ('a', 'n', 't')
# Groups: {
#     ('a', 'e', 't'): ['eat', 'tea'],
#     ('a', 'n', 't'): ['tan']
# }



# ord('c') - ord('a') = 99 - 97 = 2 idx position of count[0.. 26]
def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    # 26 slots for 'a' (index 0) through 'z' (index 25)
    count = [0] * 26

    for i in range(len(s)):
        count[ord(s[i]) - ord('a')] += 1   # +1 for s
        count[ord(t[i]) - ord('a')] -= 1   # -1 for t

    # Explicit check: every slot must balance out to 0
    for c in count:
        if c != 0:
            return False

    return True
