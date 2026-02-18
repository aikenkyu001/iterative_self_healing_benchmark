import heapq
import json

def is_match(text, pattern):
    memo = {}

    def dp(i, j):
        if (i, j) in memo:
            return memo[(i, j)]

        if j == len(pattern):
            return i == len(text)

        first_match = False
        if i < len(text):
            first_match = (text[i] == pattern[j] or pattern[j] == '.')

        if j + 1 < len(pattern) and pattern[j + 1] == '*':
            ans = dp(i, j + 2) or (first_match and dp(i + 1, j))
        else:
            ans = first_match and dp(i + 1, j + 1)

        memo[(i, j)] = ans
        return ans

    return json.dumps(dp(0, 0))