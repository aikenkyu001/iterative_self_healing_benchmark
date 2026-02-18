
import json
from heapq import heappush, heappop

def alternating_subsequence_processor(items):
    pq = []
    list_a = []
    list_b = []
    current_index = 0
    subsequence_length = 1
    target_list_is_a = True
    
    for _ in range(len(items)):
        end_index = (current_index + subsequence_length)
        subsequence = [items[i] for i in range(current_index, end_index)]
        
        if target_list_is_a:
            list_a.extend(subsequence)
        else:
            list_b.extend(subsequence)
        
        current_index = end_index
        subsequence_length += 1
        target_list_is_a = not target_list_is_a
    
    return json.dumps({"A": list_a, "B": list_b})