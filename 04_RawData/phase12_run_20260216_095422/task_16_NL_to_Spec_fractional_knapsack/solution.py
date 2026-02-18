import json

def fractional_knapsack(weights, values, capacity):
    if capacity == 0 or not weights or not values:
        return json.dumps(0.0)

    items = []
    for i in range(len(weights)):
        if weights[i] != 0:
            value_per_weight = values[i] / weights[i]
        else:
            value_per_weight = 0.0  # Handle zero weight
        items.append((weights[i], values[i], value_per_weight))

    items.sort(key=lambda item: item[2], reverse=True)

    total_value = 0.0
    remaining_capacity = float(capacity)

    for weight, value, value_per_weight in items:
        if weight <= remaining_capacity:
            total_value += value
            remaining_capacity -= weight
        else:
            fraction = remaining_capacity / weight
            total_value += value * fraction
            remaining_capacity = 0.0
            break

    return json.dumps(total_value)