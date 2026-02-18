import json

def procedural_matrix_multiplication(matrix_a: list[list[int]], matrix_b: list[list[int]]) -> str:
    # Handle empty matrices
    if not matrix_a or not matrix_b or not matrix_a[0] or not matrix_b[0]:
        if not matrix_a and not matrix_b:
            return json.dumps([])
        # Or return error if one is empty and other isn't, but for this task,
        # the dimension check will handle this implicitly.
        # If one is empty, dimensions won't match. If both are, empty list is fine.
        
    rows_a = len(matrix_a)
    cols_a = len(matrix_a[0])
    rows_b = len(matrix_b)
    cols_b = len(matrix_b[0])

    # 1. Dimension Compatibility Check
    if cols_a != rows_b:
        return json.dumps("Error: Incompatible dimensions for matrix multiplication")

    # 2. Initialize Result Matrix
    result_matrix = [[0 for _ in range(cols_b)] for _ in range(rows_a)]

    # 3. Element Calculation
    for i in range(rows_a):
        for j in range(cols_b):
            dot_product_sum = 0
            for k in range(cols_a): # or rows_b
                dot_product_sum += matrix_a[i][k] * matrix_b[k][j]
            result_matrix[i][j] = dot_product_sum

    # 4. Return Result
    return json.dumps(result_matrix)