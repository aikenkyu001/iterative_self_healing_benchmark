def skyline_problem(buildings):
    events = []
    for building in buildings:
        start_event = [building[0], building[1], building[2], 1]
        end_event = [building[-1][0], building[-1][1], building[-1][2], -1]
        events.extend([start_event, end_event])
    
    sorted_events = sorted(events, key=lambda event: (event[0], int(event[3])))
    
    max_heap = []
    current_max_height = 0
    skyline_key_points = []
    
    for event in sorted_events:
        if event[3] == 1:  # start event
            max_heap.append((event[2], event[1]))
        elif event[3] == -1:  # end event
            while max_heap and max_heap[0][0] == event[2]:
                max_heap.pop(0)
        
        while max_heap:
            new_max_height = max(max_heap)[0]
            if new_max_height != current_max_height:
                skyline_key_points.append([event[0], new_max_height])
                current_max_height = new_max_height
            else:
                max_heap.remove((new_max_height, [x for x in max_heap if x == (new_max_height, _)][0][1]))
    
    return json.dumps(skyline_key_points[::-1])