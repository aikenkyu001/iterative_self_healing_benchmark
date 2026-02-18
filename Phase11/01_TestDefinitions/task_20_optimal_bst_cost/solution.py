import json

def optimal_bst_cost(keys, frequencies):
    """
    Calculates the minimum cost of an Optimal Binary Search Tree.
    keys: sorted array of keys
    frequencies: frequencies of corresponding keys
    """
    n = len(keys)
    
    # cost[i][j] stores the optimal cost of BST for keys[i...j]
    cost = [[0] * n for _ in range(n)]
    
    # sum_freq[i][j] stores sum of frequencies from i to j
    sum_freq = [[0] * n for _ in range(n)]

    # Calculate sum_freq
    for i in range(n):
        sum_freq[i][i] = frequencies[i]
        for j in range(i + 1, n):
            sum_freq[i][j] = sum_freq[i][j-1] + frequencies[j]
            
    # For a single key
    for i in range(n):
        cost[i][i] = frequencies[i]
        
    # For chains of length L = 2, 3, ... n
    for L in range(2, n + 1):
        for i in range(n - L + 1):
            j = i + L - 1
            cost[i][j] = float('inf')
            
            # Try making each key in keys[i...j] root
            for r in range(i, j + 1):
                # c = cost if r is root
                c = 0
                if r > i: # Left child exists
                    c += cost[i][r-1]
                if r < j: # Right child exists
                    c += cost[r+1][j]
                
                c += sum_freq[i][j] # Add sum of frequencies of this subproblem
                
                if c < cost[i][j]:
                    cost[i][j] = c
                    
    return json.dumps(cost[0][n-1])
