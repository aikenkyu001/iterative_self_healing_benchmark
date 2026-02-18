import json

def procedural_quicksort(items: list[int]) -> str:
    # Helper function for the recursive quicksort logic
    def _quicksort_recursive(arr):
        if len(arr) <= 1:
            return arr

        # Choose pivot (e.g., last element)
        pivot = arr[-1]
        
        # Partition the array
        less = [x for x in arr[:-1] if x < pivot]
        greater = [x for x in arr[:-1] if x >= pivot] # Or x > pivot, depending on equal handling

        # Recursively sort sub-arrays and combine
        return _quicksort_recursive(less) + [pivot] + _quicksort_recursive(greater)

    sorted_items = _quicksort_recursive(items)
    return json.dumps(sorted_items)