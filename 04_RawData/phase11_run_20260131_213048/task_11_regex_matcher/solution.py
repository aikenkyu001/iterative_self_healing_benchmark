import json

def is_match(text, pattern):
    memo = {}
    
    def dp(i, j, current_memo):
        if (i, j) in current_memo:
            return current_memo[(i, j)]
        
        if j == len(pattern):
            return i == len(text)
        
        first_match = (i < len(text) and
                       (pattern[j] == text[i] or pattern[j] == '.'))
        
        if j + 1 < len(pattern) and pattern[j + 1] == '*':
            ans = dp(i, j + 2, current_memo) or first_match and dp(i + 1, j, current_memo)
        else:
            ans = first_match and dp(i + 1, j + 1, current_memo)
        
        return {**current_memo, (i, j): ans}
    
    result = dp(0, 0, memo)
    while isinstance(result, dict):
        i, j = next(iter(result))
        result = result[(i, j)]
    
    return str(not bool(result)).lower()