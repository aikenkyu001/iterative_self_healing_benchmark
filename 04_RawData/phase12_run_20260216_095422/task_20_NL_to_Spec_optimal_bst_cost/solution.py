import json
import math

def optimal_bst_cost(keys: list[int], freq: list[float], dummy_freq: list[float]) -> str:
    # Your implementation of the DP algorithm goes here.
    # Follow the logic from the Sigma-Lisp specification precisely.
    # The core logic should start from n = len(freq)
    n = len(freq)
    cost = [[0.0 for _ in range(n + 1)] for _ in range(n + 2)]

    # Base Case (Dummy Keys)
    for i in range(n + 1):
        cost[i + 1][i] = dummy_freq[i]

    # Main DP Loops
    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            cost[i + 1][j + 1] = math.inf
            w = sum(freq[i:j+1]) + sum(dummy_freq[i:j+2])
            for r in range(i, j + 1):
                current_cost = cost[i + 1][r] + cost[r + 2][j + 1]
                if current_cost < cost[i + 1][j + 1]:
                    cost[i + 1][j + 1] = current_cost
            cost[i + 1][j + 1] += w

    # Final Result
    return json.dumps(cost[1][n])