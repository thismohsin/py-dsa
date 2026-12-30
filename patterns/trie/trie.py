#   [ROOT BOX] (Addr: 0x10)
#   ┌─────────────────────────┐
#   │ children: { 'c': 0x20 } │───┐
#   │ is_end:   False         │   │
#   └─────────────────────────┘   │
#                                 ▼
#   [BOX 2] (Addr: 0x20) ◄────────┘
#   ┌─────────────────────────┐
#   │ children: { 'a': 0x30 } │───┐
#   │ is_end:   False         │   │
#   └─────────────────────────┘   │
#                                 ▼
#   [BOX 3] (Addr: 0x30) ◄────────┘
#   ┌───────────────────────────────────┐
#   │ children: { 't': 0x40, 'p': 0x50 }│───┬───────────────────┐
#   │ is_end:   False                   │   │                   │
#   └───────────────────────────────────┘   ▼                   ▼
#                                     [BOX 4] (0x40)      [BOX 5] (0x50)
#                                     ┌──────────────┐    ┌──────────────┐
#                                     │ children: {} │    │ children: {} │
#                                     │ is_end: True │    │ is_end: True │
#                                     └──────────────┘    └──────────────┘
#                                       ("cat" stops)       ("cap" stops)


class TrieNode:
    def __init__(self):
        self.children = {}    # Map: letter -> next TrieNode
        self.is_end = False   # True if a word stops here

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root                       # Start at root
        for ch in word:                        # Ex: 'c', then 'a', then 't'
            if ch not in curr.children:        # Track missing?
                curr.children[ch] = TrieNode() #   Build new box
            curr = curr.children[ch]           # Step onto the track
        curr.is_end = True                     # Plant the red flag (*)

    def search(self, word: str) -> bool:
        curr = self.root                       # Start at root
        for ch in word:                        # Walk letter by letter
            if ch not in curr.children:        # Dead end?
                return False                   #   Word doesn't exist
            curr = curr.children[ch]           # Move to next box
        return curr.is_end                     # True ONLY if red flag (*) is here

    def startsWith(self, prefix: str) -> bool:
        curr = self.root                       # Start at root
        for ch in prefix:                      # Walk prefix letters
            if ch not in curr.children:        # Dead end?
                return False                   #   Prefix doesn't exist
            curr = curr.children[ch]           # Move to next box
        return True                            # Made it! No flag check needed


#autocomplete
# tree for ["cat", "cap", "caby"] when you call getWordsWithPrefix("ca")
#   1. dfs(Node_a, "ca")             is_end? No. Loops keys: 't', 'p', 'b'
#      │
#      ├──► 2. dfs(Node_t, "ca" + 't' = "cat")
#      │       └── is_end? YES (*) ──► results.append("cat")
#      │       └── children: {}    ──► Done! Returns back to Node_a
#      │
#      ├──► 3. dfs(Node_p, "ca" + 'p' = "cap")
#      │       └── is_end? YES (*) ──► results.append("cap")
#      │       └── children: {}    ──► Done! Returns back to Node_a
#      │
#      └──► 4. dfs(Node_b, "ca" + 'b' = "cab")
#              └── is_end? No. Loops key: 'y'
#              └──► 5. dfs(Node_y, "cab" + 'y' = "caby")
#                      └── is_end? YES (*) ──► results.append("caby")
#                      └── children: {}    ──► Done! Returns back to Node_b

def getWordsWithPrefix(self, prefix: str) -> list[str]:
    curr = self.root
    for ch in prefix:                     # 1. Walk to end of prefix "ca"
        if ch not in curr.children:
            return []                     #    Prefix not found -> empty list
        curr = curr.children[ch]

    results = []
    def dfs(node, path):                  # 2. Explore all branches below
        if node.is_end:                   #    Found a red flag (*)?
            results.append(path)          #      Save the complete word!
        for ch, next_node in node.children.items():
            dfs(next_node, path + ch)     #    Keep walking each track

    dfs(curr, prefix)                     # Start exploring from end of "ca"
    return results                        # Returns ["cat", "cap"]



#replace
#   Input:   "the"   "cattle"   "was"   "rattled"   "by"   "the"   "battery"
#              │        │         │         │         │      │         │
#   Trie:    (miss)   [cat]*    (miss)    [rat]*    (miss) (miss)    [bat]*
#              ▼        ▼         ▼         ▼         ▼      ▼         ▼
#   Output:  "the"    "cat"     "was"     "rat"     "by"   "the"     "bat"

#                 [ROOT BOX]
#                 ┌───────────────────────────┐
#                 │ val: "" (empty)           │
#                 │ children: {'c': ──┐, 'b':─┼──┐}
#                 │ is_end: False             │  │
#                 └───────────────────┼───────┘  │
#                                     ▼          ▼
#              ┌──────────────────────┘          └──────────────────────┐
#              ▼                                                        ▼
#   [NODE 1]                                                 [NODE 4]
#   ┌─────────────────────────┐                              ┌─────────────────────────┐
#   │ val: 'c'                │                              │ val: 'b'                │
#   │ children: {'a': ──┐}    │                              │ children: {'a': ──┐}    │
#   │ is_end: False           │                              │ is_end: False           │
#   └───────────────────┼─────┘                              └───────────────────┼─────┘
#                       ▼                                                        ▼
#   [NODE 2]                                                 [NODE 5]
#   ┌─────────────────────────┐                              ┌─────────────────────────┐
#   │ val: 'a'                │                              │ val: 'a'                │
#   │ children: {'t': ──┐}    │                              │ children: {'t': ──┐}    │
#   │ is_end: False           │                              │ is_end: False           │
#   └───────────────────┼─────┘                              └───────────────────┼─────┘
#                       ▼                                                        ▼
#   [NODE 3]                                                 [NODE 6]
#   ┌─────────────────────────┐                              ┌─────────────────────────┐
#   │ val: 't'                │                              │ val: 't'                │
#   │ children: {}            │                              │ children: {}            │
#   │ is_end: True  (*)       │                              │ is_end: True  (*)       │
#   └─────────────────────────┘                              └─────────────────────────┘


#Given dictionary = ["cat", "bat", "rat"] and sentence = "the cattle was rattled by the battery", replace every word with the shortest root that starts it.
#  Trie Rule: Walk each sentence word through the Trie and STOP immediately at the VERY FIRST * (is_end = True) you hit!
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        root = TrieNode()

        # Block 1: Insert all dictionary roots (just like LC 208)
        for word in dictionary:
            curr = root
            for ch in word:
                if ch not in curr.children:
                    curr.children[ch] = TrieNode()
                curr = curr.children[ch]
            curr.is_end = True

        # Block 2: Helper to find shortest root for ONE word
        def find_root(word: str) -> str:
            curr = root
            prefix = ""
            for ch in word:
                if ch not in curr.children:
                    return word            # Dead end -> keep original word
                curr = curr.children[ch]
                prefix += ch
                if curr.is_end:            # Hit the FIRST red flag (*)!
                    return prefix          # Stop immediately (shortest root)
            return word                    # Finished word with no (*) -> keep original

        # Block 3: Replace every word in sentence
        words = sentence.split(" ")
        return " ".join(find_root(w) for w in words)

#wildcard
# c*bat - include all children of c .item [(node, value, child_node_next )]
# *bat - include all children of ""
# recursion and while
           (root)
           /    \
       'b'/      \'m'
       (b1)      (m1)
        │ 'a'     │ 'a'
       (a1)      (a2)
       / \        │ 'd'
   'd'/   \'t'   [d2]*
    [d1]* [t1]*

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    # Block 1: Standard Insert (exact same as LC 208)
    def addWord(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end = True

    # Block 2: Search with '.' Wildcard
    def search(self, word: str) -> bool:
        def dfs(index: int, node: TrieNode) -> bool:
            if index == len(word):            # Reached end of word?
                return node.is_end            #   True only if red flag (*) is here

            ch = word[index]
            if ch == ".":                     # Wildcard! Try ALL paths
                for child in node.children.values():
                    if dfs(index + 1, child): #   If ANY branch returns True, we win!
                        return True
                return False                  #   All branches failed
            else:                             # Normal letter (just like LC 208)
                if ch not in node.children:
                    return False
                return dfs(index + 1, node.children[ch])

        return dfs(0, self.root)              # Start at index 0 and root

     def search_recurse(self, word: str) -> bool:

         def can_match_from(index: int, current_node: TrieNode) -> bool:
             # 1. BASE CASE: No more letters left to check in 'word'
             if index == len(word):
                 if current_node.is_end == True:
                     return True             # Valid word ends right here!
                 else:
                     return False            # Path exists, but it's only a prefix

             # Grab the current character we need to match
             target_char = word[index]

             # 2. WILDCARD CASE ('.'): Any single letter is allowed
             if target_char == ".":
                 # Loop through every available child pointer in current_node
                 for next_letter, next_node in current_node.children.items():
                     found_match = can_match_from(index + 1, next_node)
                     if found_match == True:
                         return True         # Stop early! One working branch is enough

                 return False                # Tried every branch and all failed

             # 3. NORMAL LETTER CASE ('a'-'z'): Must match exact track
             else:
                 if target_char not in current_node.children:
                     return False            # Dead end: letter path doesn't exist

                 next_node = current_node.children[target_char]
                 return can_match_from(index + 1, next_node)

         # Kick off the search from the 1st character (index 0) at the root box
         return can_match_from(0, self.root)


