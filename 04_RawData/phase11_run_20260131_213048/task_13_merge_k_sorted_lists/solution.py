import heapq
import json

def merge_k_sorted_lists(lists):
    result = []
    min_heap = []

    for i in range(len(lists)):
        if len(lists[i]) > 0:
            heapq.heappush(min_heap, (lists[i][0], i, 1))

    while len(min_heap) > 0:
        val, list_idx, elem_idx = heapq.heappop(min_heap)
        result.append(val)

        if elem_idx < len(lists[list_idx]):
            heapq.heappush(min_heap, (lists[list_idx][elem_idx], list_idx, elem_idx + 1))

    return json.dumps(result)