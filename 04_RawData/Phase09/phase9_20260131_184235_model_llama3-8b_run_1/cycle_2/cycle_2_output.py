import json
from heapq import heappush, heappop

def alternating_subsequence_processor(items):
    pq = []
    list_a = []
    list_b = []
    
    for i in items:
        if i % 2 == 0:
            list_a.append(list[i+1:i*2+1] if i < len(items) and i+1 < len(items) else [])
        else:
            list_b.append(list[i+1:i*2+1] if i < len(items) and i+1 < len(items) else [])
    
    return json.dumps({"A": list_a, "B": list_b})