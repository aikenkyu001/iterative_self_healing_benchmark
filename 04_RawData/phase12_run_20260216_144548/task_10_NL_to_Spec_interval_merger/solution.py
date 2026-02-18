```
def merge_intervals(intervals):
    if not intervals:
        return []

    merged_intervals = []
    current_interval = intervals[0]

    for interval in intervals:
        if interval[0] <= current_interval[1]:
            current_interval = (current_interval[0], max(current_interval[1], interval[1]))
        else:
            merged_intervals.append(list(map(int, current_interval)))
            current_interval = interval

    merged_intervals.append(list(map(int, current_interval)))

    return [list(map(int, i)) for i in merged_intervals]