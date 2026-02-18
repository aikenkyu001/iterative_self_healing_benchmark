import json

def fractional_knapsack(weights, values, capacity):
    """
    Solves the fractional knapsack problem using a greedy approach.
    """
    n = len(weights)
    
    # Create a list of items, each being a tuple (value_per_unit_weight, weight, value)
    items = []
    for i in range(n):
        if weights[i] > 0: # Avoid division by zero
            items.append((values[i] / weights[i], weights[i], values[i]))
        # else: handle zero weight case, or assume positive weights

    # Sort items by value_per_unit_weight in descending order
    items.sort(key=lambda x: x[0], reverse=True)

    max_value = 0.0
    current_capacity = capacity

    for vpu, weight, value in items:
        if current_capacity <= 0:
            break
            
        if weight <= current_capacity:
            # Take the whole item
            max_value += value
            current_capacity -= weight
        else:
            # Take a fraction of the item
            fraction = current_capacity / weight
            max_value += value * fraction
            current_capacity = 0 # Knapsack is full
            break
            
    return json.dumps(max_value)
