import heapq
import json

def merge_k_sorted_lists(lists):
    """
    Merges k sorted lists into a single sorted list using a min-heap.
    """
    # The min-heap will store tuples of (value, list_index, element_index).
    # This allows us to always know which list the smallest value came from.
    min_heap = []
    
    # Initialize the heap with the first element of each non-empty list.
    for i, lst in enumerate(lists):
        if lst:
            # Push a tuple containing the value, the index of the list it came from,
            # and its index within that list.
            heapq.heappush(min_heap, (lst[0], i, 0))
            
    result = []
    
    # Continue until the heap is empty.
    while min_heap:
        # Pop the element with the smallest value from the heap.
        val, list_idx, elem_idx = heapq.heappop(min_heap)
        
        # Add this smallest value to our result list.
        result.append(val)
        
        # If the list from which the element was popped has more elements,
        # push the next element from that list into the heap.
        if elem_idx + 1 < len(lists[list_idx]):
            next_elem_idx = elem_idx + 1
            next_val = lists[list_idx][next_elem_idx]
            heapq.heappush(min_heap, (next_val, list_idx, next_elem_idx))
            
    return json.dumps(result)
