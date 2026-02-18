import heapq
import json

def fractional_knapsack(weights, values, capacity):
    n = len(weights)
    items = []
    for i in range(n):
        w = weights[i]
        v = values[i]
        if w > 0:
            items.append((v / w, w, v))

    sorted_items = sorted(items, key=lambda x: x[0], reverse=True)

    max_value = 0.0
    current_capacity = capacity

    for item in sorted_items:
        vpu = item[0]
        weight = item[1]
        value = item[2]

        if current_capacity <= 0:
            return json.dumps(max_value)

        if weight <= current_capacity:
            max_value += value
            current_capacity -= weight
        else:
            fraction = current_capacity / weight
            max_value += value * fraction
            current_capacity = 0
            break

    return json.dumps(max_value)