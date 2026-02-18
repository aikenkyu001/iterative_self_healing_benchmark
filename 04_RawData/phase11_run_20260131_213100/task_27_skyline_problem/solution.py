import heapq
import json

def skyline_problem(buildings):
    events = []
    for b in buildings:
        events.append((b[0], b[2], 2))  # Start event, type 2
        events.append((b[1], b[2], -2)) # End event, type -2

    events.sort(key=lambda x: (x[0], -x[1] if x[2] == 2 else x[1]))

    max_heap = []
    current_height = 0
    result = []

    for x, h, type in events:
        if type == 2:  # Start event
            heapq.heappush(max_heap, -h)
        else:  # End event
            max_heap.remove(-h)
            heapq.heapify(max_heap)

        new_height = -max_heap[0] if max_heap else 0

        if new_height != current_height:
            result.append([x, new_height])
            current_height = new_height

    return json.dumps(result)