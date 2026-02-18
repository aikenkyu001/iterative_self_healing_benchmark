import json
from collections import Counter

def count_characters(s):
    """
    This helper function is derived from spec_char_counter.sigmalisp.
    It counts the occurrences of characters in a string.
    Using collections.Counter is a pythonic way to achieve this.
    """
    return Counter(s)

def min_window(s, t):
    """
    This function is derived from spec_sliding_window_core.sigmalisp.
    It finds the minimum window substring in s that contains all characters of t.
    """
    if not t or not s or len(s) < len(t):
        return json.dumps("")

    # Use the helper function to get character counts for string t
    t_counts = count_characters(t)
    
    # Dictionary to store character counts for the current window
    window_counts = {}
    
    l = 0
    formed = 0
    required = len(t_counts)
    
    min_len = float('inf')
    start_index = 0
    
    for r, char_r in enumerate(s):
        # Add the new character to the window
        window_counts[char_r] = window_counts.get(char_r, 0) + 1
        
        # If the character is required and its count in the window now matches the required count
        if char_r in t_counts and window_counts[char_r] == t_counts[char_r]:
            formed += 1
            
        # While the window is valid (contains all required characters)
        while l <= r and formed == required:
            current_len = r - l + 1
            
            # Update the minimum window found so far
            if current_len < min_len:
                min_len = current_len
                start_index = l
                
            # Shrink the window from the left
            char_l = s[l]
            window_counts[char_l] -= 1
            
            # If a required character's count drops below the required count, the window is no longer valid
            if char_l in t_counts and window_counts[char_l] < t_counts[char_l]:
                formed -= 1
            
            l += 1
            
    # If no valid window was found, return an empty string
    if min_len == float('inf'):
        return json.dumps("")
    else:
        # Otherwise, return the minimum window found
        return json.dumps(s[start_index : start_index + min_len])
