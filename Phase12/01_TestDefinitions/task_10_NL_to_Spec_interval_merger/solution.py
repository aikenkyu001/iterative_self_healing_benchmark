import json

def merge_intervals(intervals):
    """
    Merges overlapping intervals.
    Intervals are assumed to be sorted by their start times.
    """
    if not intervals:
        return json.dumps([])

    # Sort intervals by their start times. This is crucial.
    # Sigma-Lisp will need to implement sorting or assume sorted input.
    # For Python, we can sort it.
    intervals.sort(key=lambda x: x[0])

    merged = []
    for interval in intervals:
        # If the merged list is empty or if the current interval does not overlap
        # with the previous merged interval, simply append it.
        if not merged or interval[0] > merged[-1][1]:
            merged.append(interval)
        else:
            # Otherwise, there is an overlap, so merge the current and previous
            # intervals by extending the end of the previous interval.
            merged[-1][1] = max(merged[-1][1], interval[1])
            
    return json.dumps(merged)
