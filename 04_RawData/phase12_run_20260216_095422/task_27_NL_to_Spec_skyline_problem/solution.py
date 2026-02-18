import json
import heapq

def skyline_problem(buildings: list[list[int]]) -> str:
    if not buildings:
        return json.dumps([])

    # 1. Event Points Generation
    events = []
    for L, R, H in buildings:
        # For a start event, type = -H (negative height) to prioritize higher buildings first
        events.append((L, -H, R)) # (x_coordinate, type/height, right_x)
        # For an end event, type = H (positive height)
        events.append((R, H, 0)) # (x_coordinate, type/height, dummy)

    # 2. Sort Events
    # Sort by x-coordinate. If x's are equal:
    #   - Start events (-H) come before end events (+H).
    #   - If both start, higher height first (smaller -H value).
    #   - If both end, smaller height first (smaller +H value).
    # The (type/height) directly handles this by sorting.
    events.sort()

    # 3. Process Events with Max-Heap
    skyline = []
    # Max-heap (store heights currently active). Python's heapq is a min-heap,
    # so store negative heights to simulate a max-heap.
    live_buildings_heights = [0] # Initialize with 0 to handle ground level
    current_max_height = 0

    for x, neg_or_pos_h, R in events:
        height = abs(neg_or_pos_h) # Actual height

        if neg_or_pos_h < 0: # Start event (neg_or_pos_h is -height)
            heapq.heappush(live_buildings_heights, neg_or_pos_h) # push -H
        else: # End event (neg_or_pos_h is height)
            # Remove the height from the heap. This is tricky with heapq.
            # One way is to remove all occurrences and re-push, or use a multiset/counter.
            # For this problem, we'll use a lazy removal approach:
            # We'll push and remove items from the heap. When `heapq.heappop` is called,
            # we check if the popped item is still relevant (i.e., its corresponding building is still active).
            # If not, pop again.
            live_buildings_heights.remove(-height) # This makes it O(N) but simpler for the prompt.
                                                    # A better approach for real-world would be using a multiset or a custom heap.
            heapq.heapify(live_buildings_heights) # Re-heapify after removal


        # After processing event, calculate new max height from active buildings
        new_max_height = -live_buildings_heights[0] if live_buildings_heights else 0 # Max height is - (smallest negative height)

        # If skyline height changes, add a key point
        if new_max_height != current_max_height:
            skyline.append([x, new_max_height])
            current_max_height = new_max_height
    
    # 4. Return Skyline (as JSON string)
    return json.dumps(skyline)