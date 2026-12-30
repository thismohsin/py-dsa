# sliding_window · Fixed Window Frequency Map · Fundamental
# Pattern: sliding_window
#
# Build a frequency map for every window of size k.
# Slide: add incoming char, remove outgoing char (delete key when count hits 0).
#
# s = "abacaba",  k = 3
# "aba" -> {'a': 2, 'b': 1}
# "bac" -> {'b': 1, 'a': 1, 'c': 1}
# "aca" -> {'a': 2, 'c': 1}
# "cab" -> {'c': 1, 'a': 1, 'b': 1}
# "aba" -> {'a': 2, 'b': 1}
#
# we freq map and clone it in [] and keep appending as we find


def fixed_window_frequency(s, k):

    freq = {}

    # Build initial window
    for i in range(k):
        char = s[i]
        freq[char] = freq.get(char, 0) + 1

    left = 0
    right = k - 1

    result = [freq.copy()]  # {'a': 2, 'b': 1}

    # abac
    while right < len(s) - 1:

        # Expand window
        right += 1  # c

        incoming = s[right]
        freq[incoming] = freq.get(incoming, 0) + 1  # {'a': 2, 'b': 1, 'c': 1}

        # Shrink window
        if right - left + 1 > k:  # abac therefore yes 3-0+1=4>3

            outgoing = s[left]        # take outgoing element
            freq[outgoing] -= 1       # reduce frequency of outgoing element

            if freq[outgoing] == 0:   # if outgoing element frequency is 0 remove element
                del freq[outgoing]

            left += 1                 # move left fwd

        # Process valid window
        if right - left + 1 == k:    # bac therefore yes 3-1+1=3
            result.append(freq.copy())  # {'a': 1, 'b': 1, 'c': 1}

    return result


if __name__ == "__main__":
    s = "abacaba"
    k = 3
    print(f"s={s!r}, k={k}")
    for window, freq in zip([s[i:i+k] for i in range(len(s)-k+1)], fixed_window_frequency(s, k)):
        print(f"  {window!r} -> {freq}")
    # Expected:
    # 'aba' -> {'a': 2, 'b': 1}
    # 'bac' -> {'b': 1, 'a': 1, 'c': 1}
    # 'aca' -> {'a': 2, 'c': 1}
    # 'cab' -> {'c': 1, 'a': 1, 'b': 1}
    # 'aba' -> {'a': 2, 'b': 1}
