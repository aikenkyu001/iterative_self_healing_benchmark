import heapq
import json

def custom_bitmask_grouper(numbers, bitmask):
    zero_group = []
    non_zero_group = []
    for num in numbers:
        if (num & bitmask) == 0:
            zero_group.append(num)
        else:
            non_zero_group.append(num)
    result_dict = {"zero": zero_group, "non_zero": non_zero_group}
    return json.dumps(result_dict)