def merge_intervals(intervals):
    if not intervals:
        return []

    intervals.sort(key=lambda x: x[0])
    merged_intervals = []
    current_interval = intervals[0]

    for i in range(1, len(intervals)):
        next_interval = intervals[i]
        if next_interval[0] <= current_interval[1]:
            current_interval[1] = max(current_interval[1], next_interval[1])
        else:
            merged_intervals.append(current_interval)
            current_interval = next_interval

    merged_intervals.append(current_interval)
    return merged_intervals