import json

def procedural_quicksort(items):
    """
    Sorts a list of items using a procedural quicksort algorithm.
    """
    if not items:
        return json.dumps([])

    result_items = list(items)

    def partition(arr, low, high):
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def quicksort_recursive(arr, low, high):
        if low < high:
            pi = partition(arr, low, high)
            quicksort_recursive(arr, low, pi - 1)
            quicksort_recursive(arr, pi + 1, high)
        return arr

    quicksort_recursive(result_items, 0, len(result_items) - 1)
    return json.dumps(result_items)
