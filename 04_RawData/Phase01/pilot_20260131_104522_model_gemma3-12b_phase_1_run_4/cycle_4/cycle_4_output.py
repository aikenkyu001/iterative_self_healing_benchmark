import heapq
import json

def safe_get_2d(list_, r, c, default):
    if r < len(list_) and c < len(list_[r]):
        return list_[r][c]
    else:
        return default

def alternating_subsequence_processor(items):
    list_a = []
    list_b = []
    current_index = 0
    subsequence_length = 0
    target_list_is_a = True

    for i in range(len(items)):
        subsequence_length += 1
        subsequence = items[current_index:min(current_index + subsequence_length, len(items))]
        
        if target_list_is_a:
            list_a.extend(subsequence)
        else:
            list_b.extend(subsequence)
        
        current_index = min(current_index + subsequence_length, len(items))
        target_list_is_a = not target_list_is_a

    return json.dumps({"A": list_a, "B": list_b})