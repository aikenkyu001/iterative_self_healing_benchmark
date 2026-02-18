import json
import heapq

def optimal_bst_cost(keys, frequencies):
    n = len(keys)
    cost = [[0]*n for _ in range(n)]
    sum_freq = [[0]*n for _ in range(n)]

    # Calculate sum_freq
    for i in range(n):
        sum_freq[i][i] = frequencies[i]
        for j in range(i+1, n):
            sum_freq[i][j] = sum_freq[i][j-1] + frequencies[j]

    # For a single key (chains of length 1)
    for i in range(n):
        cost[i][i] = frequencies[i]

    # For chains of length L = 2, 3, ... n
    for L in range(2, n+1):
        for i in range(n-L+1):
            j = i + L - 1
            min_subtree_cost = float('inf')
            for r in range(i, j+1):
                current_subtree_cost = cost[i][r-1] if r > i else 0
                current_subtree_cost += cost[r+1][j] if r < j else 0
                if current_subtree_cost < min_subtree_cost:
                    min_subtree_cost = current_subtree_cost
            cost[i][j] = min_subtree_cost + sum_freq[i][j]

    return json.dumps([[int(x) for x in row] for row in cost[0][n-1:]])

def len(list):
    return len(list)

def get_element(lst, index):
    return lst[index]

def make_2d_list(rows, cols, initial_value):
    return [[initial_value]*cols for _ in range(rows)]

def get_element_2d(matrix, row, col):
    return matrix[row][col]

def set_element_2d(matrix, row, col, value):
    matrix[row][col] = value

def infinity():
    return float('inf')

def add(val1, val2):
    return val1 + val2

def subtract(val1, val2):
    return val1 - val2

def less_than(val1, val2):
    return val1 < val2

def greater_than(val1, val2):
    return val1 > val2

def less_than_or_equal_to(val1, val2):
    return val1 <= val2

def equal_to(val1, val2):
    return val1 == val2

def progn(expr1, expr2):
    return expr1, expr2

def setf(variable, value):
    variable = value
    return variable

def loop(for_, from_, to_, do_):
    for i in range(from_, to_+1):
        do_(i)