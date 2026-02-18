import json

def is_match(text, pattern):
    """
    Checks if text matches pattern supporting '.' and '*'.
    This implementation uses a top-down dynamic programming approach with memoization.
    """
    memo = {} # Memoization for dynamic programming

    def dp(i, j):
        if (i, j) in memo:
            return memo[(i, j)]

        # Base cases
        if j == len(pattern): # Pattern exhausted
            return i == len(text) # Text must also be exhausted
        
        # Check if current characters match
        first_match = (i < len(text) and 
                       (pattern[j] == text[i] or pattern[j] == '.'))
        
        # Check if the next character in pattern is '*'
        if j + 1 < len(pattern) and pattern[j+1] == '*':
            # Case 1: '*' matches zero preceding element (skip x* in pattern)
            # Case 2: '*' matches one or more preceding element (match current and re-evaluate x*)
            ans = (dp(i, j + 2) or 
                   (first_match and dp(i + 1, j)))
        else:
            # No '*' or end of pattern; normal match if first chars match and rest matches
            ans = first_match and dp(i + 1, j + 1)
        
        memo[(i, j)] = ans
        return ans

    result = dp(0, 0)
    return json.dumps(result)