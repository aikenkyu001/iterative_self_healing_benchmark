import json
import math

def optimal_bst_cost(keys: list[int], freq: list[float], dummy_freq: list[float]) -> str:
    n = len(freq)
    cost = [[math.inf for _ in range(n + 1)] for _ in range(n + 2)]

    for i in range(n + 1):
        cost[i + 1][i] = dummy_freq[i]

    for length in range(1, n + 1):
        for i in range(n - length):
            j = i + length - 1
            w = sum(freq[i:j+1]) + sum(dummy_freq[i:j+2])
            cost[i + 1][j + 1] = w
            for r in range(i, j + 1):
                current_cost = cost[i + 1][r] + cost[r + 2][j + 1]
                if current_cost < cost[i + 1][j + 1]:
                    cost[i + 1][j + 1] = current_cost

    # Initialize minimum cost to infinity
    min_cost = math.inf

    # Find the minimum cost
    for i in range(1, n + 1):
        min_cost = min(min_cost, cost[i][n])

    # Return the minimum cost as a string
    return json.dumps(min_cost)