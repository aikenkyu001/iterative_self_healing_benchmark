import json

def procedural_quicksort(items: list[int]) -> str:
    def _quicksort_recursive(arr):
        if len(arr) <= 1:
            return arr

        pivot = arr[-1]
        
        less = [x for x in arr[:-1] if x < pivot]
        greater = [x for x in arr[:-1] if x >= pivot]

        return _quicksort_recursive(less) + [pivot] + _quicksort_recursive(greater)

    sorted_items = _quicksort_recursive(items)
    return json.dumps(sorted_items)