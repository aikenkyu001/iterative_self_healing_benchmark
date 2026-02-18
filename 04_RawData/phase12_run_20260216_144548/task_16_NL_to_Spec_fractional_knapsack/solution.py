def fractional_knapsack(weights, values, capacity):
    if capacity == 0 or (not weights and not values):
        return '0.0'

    items = [(weight, value) for weight, value in zip(weights, values)]
    items.sort(key=lambda item: item[1] / item[0], reverse=True)

    total_value = 0.0
    remaining_capacity = capacity

    while items and remaining_capacity > 0:
        max_value_per_weight = 0
        best_item_index = None
        for i, (weight, value) in enumerate(items):
            if weight <= remaining_capacity and value / weight > max_value_per_weight:
                max_value_per_weight = value / weight
                best_item_index = i
        if best_item_index is not None:
            item = items.pop(best_item_index)
            if item[0] <= remaining_capacity:
                total_value += item[1]
                remaining_capacity -= item[0]
            else:
                fraction = min((remaining_capacity + item[0] - 1) / item[0], 1.0)
                total_value += item[1] * fraction
                remaining_capacity -= int(fraction * item[0])

    return str(float(total_value))