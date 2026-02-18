import heapq
import json

def min_window(s, t):
    len_s = len(s)
    len_t = len(t)

    if len_t == 0 or len_t > len_s:
        return json.dumps("")

    t_counts = {}
    for char in t:
        t_counts[char] = t_counts.get(char, 0) + 1

    window_counts = {}
    formed = 0
    required = len(t_counts)
    l = 0
    min_len = len_s + 1
    result_l = -1

    for r in range(len_s):
        char = s[r]
        window_counts[char] = window_counts.get(char, 0) + 1

        if char in t_counts and window_counts[char] == t_counts[char]:
            formed += 1

        while formed == required:
            current_len = r - l + 1
            if current_len < min_len:
                min_len = current_len
                result_l = l

            char_l = s[l]
            window_counts[char_l] -= 1

            if char_l in t_counts and window_counts[char_l] < t_counts[char_l]:
                formed -= 1

            l += 1

    if min_len == len_s + 1:
        return json.dumps("")
    else:
        return json.dumps(s[result_l:result_l + min_len])