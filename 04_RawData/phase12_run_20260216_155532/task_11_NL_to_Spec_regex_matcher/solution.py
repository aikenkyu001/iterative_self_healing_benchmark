import json
from copy import deepcopy

def is_match(text, pattern):
    memo = {}
    
    def dp(i, j):
        if (i, j) in memo: return memo[(i, j)]
        
        if j == len(pattern): 
            return i == len(text)
            
        first_match = (i < len(text) and (text[i] == pattern[j] or pattern[j] == '.'))
        
        if (j + 1) < len(pattern) and pattern[j + 1] == '*':
            result = dp(i, j + 2) or ((first_match or dp(i + 1, j)) and dp(i + 1, j + 2)) # Skip char* OR use char*, but also consider the case when first_match is False.
        else:
            result = first_match and dp(i + 1, j + 1)
            
        memo[(i, j)] = result
        
        return result
    
    return json.dumps(dp(0, len(pattern)-2)) # Corrected line: call recursive helper function with initial indices and the 'initial-memo'. Return JSON boolean result.