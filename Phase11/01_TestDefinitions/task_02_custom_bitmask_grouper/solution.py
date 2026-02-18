import json

def custom_bitmask_grouper(numbers, bitmask):
    """
    Groups a list of integers into two lists based on whether their bitwise AND
    with a given bitmask is zero or non-zero.
    Returns a JSON string of a dictionary with keys "zero" and "non_zero".
    """
    zero_group = []
    non_zero_group = []

    for num in numbers:
        if (num & bitmask) == 0:
            zero_group.append(num)
        else:
            non_zero_group.append(num)
            
    return json.dumps({"zero": zero_group, "non_zero": non_zero_group})
