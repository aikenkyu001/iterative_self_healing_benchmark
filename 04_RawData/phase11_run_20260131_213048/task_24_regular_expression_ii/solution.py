import heapq
from json import dumps

def regex_match(s, p):
    n = len(s)
    m = len(p)
    dp = [[False] * (m + 1) for _ in range(n + 1)]

    dp[0][0] = True

    for j in range(1, m + 1):
        if p[j - 1] == '*':
            dp[0][j] = dp[0][j - 2]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if p[j - 1] == '*':
                val1 = dp[i][j - 2]
                val2 = False
                if (p[j - 2] == s[i - 1] or p[j - 2] == '.'):
                    val2 = dp[i - 1][j]
                dp[i][j] = val1 or val2
            else:
                if (p[j - 1] == s[i - 1] or p[j - 1] == '.'):
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = False

    return dumps([[dp[n][m]]])