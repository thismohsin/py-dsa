# Inputs: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
# o/p = 5
#
#   "hit"  --->  "hot"  --->  "dot"  --->  "dog"  --->  "cog"
#    (1)          (2)          (3)          (4)          (5)
#
#
# Step 1:  Queue: ["hit"]
#           └── Neighbors in wordList: ["hot"]  (removed from unvisited_words)
#
# Step 2:  Queue: ["hot"]
#           └── Neighbors in wordList: ["dot", "lot"]
#
# Step 3:  Queue: ["dot", "lot"]
#           ├── "dot" -> ["dog"]
#           └── "lot" -> ["log"]
#
# Step 4:  Queue: ["dog", "log"]
#           ├── "dog" -> ["cog"]
#           └── "log" -> (already removed "cog"!)
#
# Step 5:  Queue: ["cog"]
#           └── word == endWord ("cog")!  --->  Returns steps = 5

#              "hit"
#                |  (shares "h*t")
#              "hot"
#             /     \  (both share "*ot")
#          "dot"   "lot"
#
#            |       |  (share "d*g" / "l*g")
#          "dog"   "log"
#             \     /  (both share "*og")
#              "cog"
#
# "Starts with...", "Prefix", "Autocomplete", "Dictionary search"	Trie
# "Shortest transformation", "Minimum steps", "Change 1 character at a time"	Graph + BFS (Queue)

from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        # ==========================================
        # LAYER 1: SETUP & EDGE CASE
        # ==========================================
        unvisited_words = set(wordList)  # Fast O(1) lookup + acts as 'visited' tracker!

        if endWord not in unvisited_words:
            return 0

        # ==========================================
        # LAYER 2: HELPER TO FIND 1-LETTER NEIGHBORS
        # ==========================================
        def get_next_words(current_word: str) -> list[str]:
            valid_neighbors = []

            for i in range(len(current_word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    # Swap letter at index i with ch
                    candidate = current_word[:i] + ch + current_word[i + 1:]

                    if candidate in unvisited_words:
                        unvisited_words.remove(candidate)  # Mark visited immediately!
                        valid_neighbors.append(candidate)

            return valid_neighbors

        # ==========================================
        # LAYER 3: RIPPLE LEVEL BY LEVEL (BFS)
        # ==========================================
        queue = deque([beginWord])
        steps = 1  # Start at 1 because beginWord counts as the first word

        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()

                if word == endWord:
                    return steps

                for next_word in get_next_words(word):
                    queue.append(next_word)

            steps += 1

        # ==========================================
        # LAYER 4: NO PATH FOUND
        # ==========================================
        return 0


