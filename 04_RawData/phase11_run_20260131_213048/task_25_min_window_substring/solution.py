import heapq
from collections import defaultdict, Counter

def min_window(s, t):
    len_s = len(s)
    len_t = len(t)

    if not t or len_t > len_s:
        return '""'

    t_counts = defaultdict(int)
    for char in t:
        t_counts[char] += 1

    window_counts = defaultdict(int)
    formed = 0
    required = len(t_counts)

    min_len = len_s + 1
    result_l = -1

    for r in range(len_s):
        char = s[r]
        window_counts[char] += 1

        if t_counts[char] == window_counts[char]:
            formed += 1

        while formed == required:
            current_len = r - l + 1
            if current_len < min_len:
                min_len = current_len
                result_l = l
            char_l = s[l]
            window_counts[char_l] -= 1

            if t_counts[char_l] > window_counts[char_l]:
                formed -= 1
            else:
                break
            l += 1

        if r - l + 1 > min_len:
            return '""'
        return '"' + s[result_l:result_l+min_len] + '"'