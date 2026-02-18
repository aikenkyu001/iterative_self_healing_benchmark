import heapq

def merge_k_sorted_lists(lists: list[list[int]]) -> list[int]:
    """
    Merge 'k' sorted lists into one single sorted list.

    Args:
    lists (list[list[int]]): A list of 'k' lists, where each inner list is already sorted in ascending order.

    Returns:
    list[int]: A single sorted list containing all elements from the input lists.
    """
    # Handle edge case: If lists is empty, return an empty list []
    if not lists:
        return []

    # Initialize an empty min_heap
    min_heap = []

    # Initialize an empty result list to store the merged elements
    result = []

    # Iterate through the k input lists using their index i (from 0 to len(lists) - 1)
    for i, current_list in enumerate(lists):
        # If current_list is not empty
        if current_list:
            # Push the first element of current_list onto the min_heap
            # The tuple pushed onto the heap should contain:
            # 1. The value of the element (current_list[0])
            # 2. The index of the list from which this element came (i)
            # 3. The index of the element within that list (0)
            heapq.heappush(min_heap, (current_list[0], i, 0))

    # While min_heap is not empty
    while min_heap:
        # Pop the smallest element from the min_heap
        value, list_idx, element_idx = heapq.heappop(min_heap)

        # Append the value to the result
        result.append(value)

        # Get the next element index
        next_element_idx = element_idx + 1

        # If next_element_idx is less than len(lists[list_idx]) (meaning there are more elements in this list)
        if next_element_idx < len(lists[list_idx]):
            # Get the next value
            next_value = lists[list_idx][next_element_idx]

            # Push the next value onto the min_heap
            heapq.heappush(min_heap, (next_value, list_idx, next_element_idx))

    # Return the result
    return result