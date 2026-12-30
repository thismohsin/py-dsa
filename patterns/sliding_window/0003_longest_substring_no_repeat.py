# 0003 · Longest Substring Without Repeating Characters · Medium
# https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Pattern: sliding_window
#
# s = "abcabcbb"
# a b c
# a=1 b=1 c=1  -> length 3
# abc = 3
#  bca = 3
#   cab = 3
#    abc = 3
#     no more combination
#
# max = 3
#
# All valid windows:
# ['a', 'ab', 'abc', 'bca', 'cab', 'abc', 'cb', 'b']
#
# Longest windows:
# ['abc', 'bca', 'cab', 'abc']
#
# Final Answer: 3
#
# VARIABLE WINDOW RULE:
#   Expand:  add fast_char to freq map
#   Shrink:  while char_freq[fast_char] > 1, remove slow_char from left and left++
#   Track:   reset longest_windows list when new max found, append when == max


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0                  # Slow pointer
        right = 0                 # Fast pointer

        char_freq = {}            # Track character frequencies

        max_len = 0               # Previous maximum length
        all_valid = []            # Store all valid windows
        longest_windows = []      # Store longest windows

        while right < len(s):

            # STEP 1: Fast pointer picks a new character
            fast_char = s[right]

            # STEP 2: Add fast character to the window
            char_freq[fast_char] = char_freq.get(fast_char, 0) + 1

            # STEP 3: Shrink if duplicate exists
            while char_freq[fast_char] > 1:

                # Identify character leaving the window
                slow_char = s[left]

                # Remove its frequency
                char_freq[slow_char] -= 1

                # Delete if frequency becomes zero
                if char_freq[slow_char] == 0:
                    del char_freq[slow_char]

                # Move slow pointer
                left += 1

            # STEP 4: Current window is valid
            window = s[left:right + 1]

            # STEP 5: Collect all valid windows
            all_valid.append(window)

            # STEP 6: Update maximum length
            # we could do max_len = max(max_len, right - left + 1)
            # but to reset longest_windows we use traditional if
            if right - left + 1 > max_len:
                max_len = right - left + 1
                longest_windows = []  # clean up old gathered data if new length known

            # STEP 7: Collect windows matching maximum length
            if right - left + 1 == max_len:
                longest_windows.append(window)  # add/append new data of maxlen

            # STEP 8: Move fast pointer
            right += 1

        return max_len


test_cases = [
    {"input": ("abcabcbb",), "expected": 3},
    {"input": ("bbbbb",),    "expected": 1},
    {"input": ("pwwkew",),   "expected": 3},
    {"input": ("",),         "expected": 0},
]

if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
    from patterns._runner import run_tests
    run_tests(Solution, test_cases)

    print("\n--- DEBUG: s='abcabcbb' ---")
    s = "abcabcbb"
    left = 0
    right = 0
    char_freq = {}
    max_len = 0
    all_valid = []
    longest_windows = []
    while right < len(s):
        fast_char = s[right]
        char_freq[fast_char] = char_freq.get(fast_char, 0) + 1
        while char_freq[fast_char] > 1:
            slow_char = s[left]
            char_freq[slow_char] -= 1
            if char_freq[slow_char] == 0:
                del char_freq[slow_char]
            left += 1
        window = s[left:right + 1]
        all_valid.append(window)
        if right - left + 1 > max_len:
            max_len = right - left + 1
            longest_windows = []
        if right - left + 1 == max_len:
            longest_windows.append(window)
        right += 1
    print("All valid windows:", all_valid)
    print("Maximum length:", max_len)
    print("Longest windows:", longest_windows)
