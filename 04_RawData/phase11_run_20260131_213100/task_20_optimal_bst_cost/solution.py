import heapq
import json

def optimal_bst_cost(keys, frequencies):
    n = len(keys)
    cost = [[0] * n for _ in range(n)]
    sum_freq = [[0] * n for _ in range(n)]

    # Calculate sum_freq
    for i in range(n):
        sum_freq[i][i] = frequencies[i]
        for j in range(i + 1, n):
            sum_freq[i][j] = sum_freq[i][j-1] + frequencies[j]

    # For a single key (chains of length 1)
    for i in range(n):
        cost[i][i] = frequencies[i]

    # For chains of length L = 2, 3, ... n
    for L in range(2, n + 1):
        for i in range(n - L + 1):
            j = i + L - 1
            min_subtree_cost = float('inf')

            for r in range(i, j + 1):
                current_subtree_cost = 0
                if r > i:
                    current_subtree_cost += cost[i][r-1]
                if r < j:
                    current_subtree_cost += cost[r+1][j]

                if current_subtree_cost < min_subtree_cost:
                    min_subtree_cost = current_subtree_cost

            cost[i][j] = min_subtree_cost + sum_freq[i][j]

    return json.dumps(cost[0][n-1])