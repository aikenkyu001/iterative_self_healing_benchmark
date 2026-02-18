import heapq

def merge_k_sorted_lists(lists: list[list[int]]) -> list[int]:
    """
    Merges k sorted lists into one sorted list.

    Args:
        lists: A list of k sorted lists.

    Returns:
        A single sorted list containing all elements from the input lists.
    """
    if not lists:
        return []

    min_heap = []
    result = []

    for i in range(len(lists)):
        current_list = lists[i]
        if current_list:
            heapq.heappush(min_heap, (current_list[0], i, 0))

    while min_heap:
        value, list_idx, element_idx = heapq.heappop(min_heap)
        result.append(value)
        next_element_idx = element_idx + 1
        if next_element_idx < len(lists[list_idx]):
            next_value = lists[list_idx][next_element_idx]
            heapq.heappush(min_heap, (next_value, list_idx, next_element_idx))

    return result