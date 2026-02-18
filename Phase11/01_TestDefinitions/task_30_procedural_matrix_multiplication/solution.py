import json

def procedural_matrix_multiplication(matrix_a, matrix_b):
    """
    Multiplies two matrices using a procedural, triple-nested-loop algorithm.
    """
    rows_a = len(matrix_a)
    if rows_a == 0:
        return json.dumps([])
    cols_a = len(matrix_a[0])
    
    rows_b = len(matrix_b)
    if rows_b == 0:
        return json.dumps([])
    cols_b = len(matrix_b[0])

    if cols_a != rows_b:
        return json.dumps("Error: Incompatible dimensions for matrix multiplication")

    result_matrix = [[0 for _ in range(cols_b)] for _ in range(rows_a)]

    for i in range(rows_a):
        for j in range(cols_b):
            sum_val = 0
            for k in range(cols_a):
                sum_val += matrix_a[i][k] * matrix_b[k][j]
            result_matrix[i][j] = sum_val
            
    return json.dumps(result_matrix)
