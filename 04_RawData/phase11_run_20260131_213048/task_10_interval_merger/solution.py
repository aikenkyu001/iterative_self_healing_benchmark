import json
import heapq

def merge_intervals(intervals):
    if not intervals:
        return json.dumps([])
    
    intervals.sort(key=lambda x: x[0])  # Explicitly sort the intervals
    
    merged = []
    
    for interval in intervals:
        if not merged or interval[0] > merged[-1][1]:
            merged.append(interval)  # Append current interval if no overlap
        else:
            merged[-1][1] = max(merged[-1][1], interval[1])  # Merge overlap
    
    return json.dumps(merged)