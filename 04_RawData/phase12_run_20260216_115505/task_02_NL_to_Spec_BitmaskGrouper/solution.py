import json

def custom_bitmask_grouper(numbers, bitmask):
    zero_group = []
    non_zero_group = []

    for num in numbers:
        and_result = num & bitmask
        if and_result == 0:
            zero_group.append(num)
        else:
            non_zero_group.append(num)

    result_map = {
        'zero': zero_group,
        'non_zero': non_zero_group
    }

    return json.dumps(result_map)

# Test the function
numbers = [1, 2, 3, 4, 5]
bitmask = 1
print(custom_bitmask_grouper(numbers, bitmask))