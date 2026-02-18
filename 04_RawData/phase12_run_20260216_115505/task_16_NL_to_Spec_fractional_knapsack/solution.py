import json
import copy

class Item:
    def __init__(self, weight, value):
        self.weight = weight
        self.value = value

    def get_ratio(self):
        if self.weight == 0:
            return float('inf')
        return self.value / self.weight

def is_safe(items, capacity):
    return any(item.weight <= capacity for item in items)

def find_empty_cell(items, capacity):
    for i, item in enumerate(items):
        if item.weight <= capacity:
            return i
    return -1

def fractional_knapsack(weights, values, capacity):
    # Initial checks
    if capacity == 0 or (len(weights) == 0 or len(values) == 0):
        return json.dumps(0.0)

    # Item representation
    items = [Item(weights[i], values[i]) for i in range(len(weights))]

    # Sorting
    items.sort(key=lambda item: item.get_ratio(), reverse=True)

    # Greedy selection
    total_value = 0.0
    remaining_capacity = capacity

    for item in items:
        if item.weight <= remaining_capacity:
            total_value += item.value
            remaining_capacity -= item.weight
        else:
            fraction = remaining_capacity / item.weight
            total_value += item.value * fraction
            break

    # Return value
    return json.dumps(total_value)