import json
import math

def optimal_bst_cost(keys: list[int], freq: list[float], dummy_freq: list[float]) -> str:
    n = len(freq)
    
    cost = [[0.0 for _ in range(n + 1)] for _ in range(n + 2)]
    
    for i in range(n + 1):
        cost[i][i] = dummy_freq[i]
    
    for length in range(1, n + 1):
        for i in range(0, n - length + 1):
            j = i + length - 1
            cost[i + 1][j + 1] = math.inf
            w = sum(freq[i:j+1]) + sum(dummy_freq[i:j+2])
            for r in range(i, j + 1):
                current_cost = cost[i + 1][r] + cost[r + 2][j + 1]
                if current_cost < cost[i + 1][j + 1]:
                    cost[i + 1][j + 1] = current_cost
            cost[i + 1][j + 1] += w
    
    return json.dumps(cost[1][n])