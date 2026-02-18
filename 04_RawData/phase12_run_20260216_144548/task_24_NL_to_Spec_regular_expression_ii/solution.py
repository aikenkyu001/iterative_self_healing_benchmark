def regex_match(s: str, p: str) -> bool:
    m = len(s)
    n = len(p)

    # 1. Initialize DP Table
    # dp[i][j] will be True if s[:i] matches p[:j]
    dp = [[False] * (n + 1) for _ in range(m + 1)]

    # Base Case: empty string matches empty pattern
    dp[0][0] = True

    # 2. Base Cases for Pattern with '*'
    # Handles patterns like a*, a*b*, which can match an empty string
    for j in range(1, n + 1):
        if p[j - 1] == '*':
            # '*' matches zero occurrences of the preceding element
            dp[0][j] = dp[0][j - 2]

    # 3. Filling the DP Table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            s_char = s[i - 1]
            p_char = p[j - 1]

            if p_char == '*':
                # Case 1: '*' matches zero occurrences of the preceding element
                val1 = dp[i][j - 2]

                # Case 2: '*' matches one or more occurrences of the preceding element
                # Requires s_char to match p[j-2] (or p[j-2] is '.')
                match_preceding = (p[j - 2] == '.' or p[j - 2] == s_char)
                val2 = False
                if match_preceding:
                    val2 = dp[i - 1][j]
                
                dp[i][j] = val1 or val2
            elif p_char == '.' or p_char == s_char:
                # Regular character match or '.' match
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # No match
                dp[i][j] = False
            
    # 4. Final Result
    return dp[m][n]