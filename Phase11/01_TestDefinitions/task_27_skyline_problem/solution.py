import heapq
import json

def skyline_problem(buildings):
    """
    Calculates the skyline of a list of buildings using a sweep-line algorithm.
    This is a self-contained solution with all helper logic included.
    """

    # --- Helper 1: Event Generation and Sorting ---
    def create_and_sort_events(buildings):
        events = []
        for left, right, height in buildings:
            events.append((left, height, 1))  # Type 1 for start
            events.append((right, height, -1)) # Type -1 for end
        
        # Sort events: by x-coordinate, then by type (start before end), then by height
        events.sort(key=lambda e: (e[0], -e[2], -e[1] if e[2] == 1 else e[1]))
        return events

    # --- Helper 2: Max-Heap with Lazy Remove ---
    class MaxHeap:
        def __init__(self):
            self.heap = []
            self.removed = {}

        def push(self, item):
            heapq.heappush(self.heap, -item)

        def remove(self, item):
            self.removed[item] = self.removed.get(item, 0) + 1

        def peek(self):
            while self.heap and -self.heap[0] in self.removed and self.removed[-self.heap[0]] > 0:
                item = -heapq.heappop(self.heap)
                self.removed[item] -= 1
            return -self.heap[0] if self.heap else 0

    # --- Main Skyline Algorithm ---
    if not buildings:
        return json.dumps([])

    events = create_and_sort_events(buildings)
    max_heap = MaxHeap()
    max_heap.push(0)
    current_height = 0
    result = []

    for x, h, type in events:
        if type == 1: # Start
            max_heap.push(h)
        else: # End
            max_heap.remove(h)
        
        new_height = max_heap.peek()

        if new_height != current_height:
            result.append([x, new_height])
            current_height = new_height

    # --- Post-processing to clean up the result ---
    if not result:
        return json.dumps([])
        
    # Merge vertical lines (points with the same x-coordinate)
    merged_result = [result[0]]
    for i in range(1, len(result)):
        if result[i][0] == merged_result[-1][0]:
            merged_result[-1][1] = result[i][1]
        else:
            merged_result.append(result[i])

    # Remove redundant horizontal lines
    final_result = [merged_result[0]]
    for i in range(1, len(merged_result)):
        if merged_result[i][1] != final_result[-1][1]:
            final_result.append(merged_result[i])
            
    return json.dumps(final_result)