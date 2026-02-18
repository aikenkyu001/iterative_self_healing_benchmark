import collections

def min_window(s: str, t: str) -> str:
    """
    Finds the minimum window substring in s that contains all characters in t.

    Args:
        s: The string to search in.
        t: The string containing the characters to find.

    Returns:
        The minimum window substring, or "" if no such substring exists.
    """
    if not t:
        return ""
    if not s:
        return ""

    t_counts = collections.Counter(t)
    window_counts = collections.Counter()
    formed_chars = 0
    l = 0
    min_len = float('inf')
    min_window_start = 0

    for r in range(len(s)):
        char_r = s[r]
        window_counts[char_r] += 1

        if char_r in t_counts and window_counts[char_r] == t_counts[char_r]:
            formed_chars += 1

        while formed_chars == len(t_counts):
            if r - l + 1 < min_len:
                min_len = r - l + 1
                min_window_start = l

            char_l = s[l]
            window_counts[char_l] -= 1

            if char_l in t_counts and window_counts[char_l] < t_counts[char_l]:
                formed_chars -= 1

            l += 1

    if min_len == float('inf'):
        return ""
    else:
        return s[min_window_start : min_window_start + min_len]