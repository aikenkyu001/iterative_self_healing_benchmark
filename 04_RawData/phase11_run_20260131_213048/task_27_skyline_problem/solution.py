import heapq
import json

def skyline_problem(buildings):
    events = []
    for b in buildings:
        events.append([b[0], b[2], 1])  # Start event
        events.append([b[1], b[2], -1])  # End event
    
    n = len(events)
    for i in range(n-1):
        for j in range(n-i-2):
            event1 = events[j]
            event2 = events[j+1]
            x1, h1, t1 = event1
            x2, h2, t2 = event2
            
            needs_swap = False
            
            if x1 > x2:
                needs_swap = True
                
            if x1 == x2:
                if t1 == -1 and t2 == 1:
                    needs_swap = True
                elif t1 == 1 and t2 == 1:
                    if h1 < h2:
                        needs_swap = True
                elif t1 == -1 and t2 == -1:
                    if h1 > h2:
                        needs_swap = True
                
            if needs_swap:
                events[j], events[j+1] = events[j+1], events[j]
    
    max_heap = [0]
    current_height = 0
    result = []
    
    for event in events:
        x, h, t = event
        
        if t == 1:  # Start event
            heapq.heappush(max_heap, -h)
        else:  # End event
            while max_heap and -max_heap[0] > h:
                heapq.heappop(max_heap)
            heapq.heapify(max_heap)
        
        new_height = -max_heap[0]
        if new_height != current_height:
            result.append([x, new_height])
            current_height = new_height
    
    return json.dumps(result)