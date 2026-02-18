import copy
import json

def custom_bitmask_grouper(numbers, bitmask):
    zero_group = []
    non_zero_group = []
    for num in numbers:
        result = num & bitmask
        if result == 0:
            zero_group.append(num)
        else:
            non_zero_group.append(num)
    json_data = {"zero": zero_group, "non_zero": non_zero_group}
    return json.dumps(json_data)