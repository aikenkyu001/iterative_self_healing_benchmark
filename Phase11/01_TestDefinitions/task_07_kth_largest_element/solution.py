import json
import heapq

def find_kth_largest(nums, k):
    """
    Finds the k-th largest element in an unsorted array using a min-heap.
    """
    # Create a min-heap
    min_heap = []
    
    for num in nums:
        # Push elements onto the heap
        heapq.heappush(min_heap, num)
        # If heap size exceeds k, remove the smallest element (root of min-heap)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
            
    # The k-th largest element is the root of the min-heap
    return json.dumps(min_heap[0])
