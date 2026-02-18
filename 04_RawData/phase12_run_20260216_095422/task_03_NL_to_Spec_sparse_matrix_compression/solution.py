import copy
import json

def compress_sparse_matrix(matrix):
    """Compresses a sparse matrix into a compressed form and decompresses it back.

    Args:
      matrix: A 2D list (jagged array) representing the sparse matrix.

    Returns:
      A JSON string of a dictionary containing two keys:
      - 'compressed_form': A list of lists (tuples) where each inner list/tuple
        represents a non-zero element in the format [row, column, value].
      - 'decompressed_form': A 2D list representing the decompressed matrix,
        with missing elements treated as 0.
    """
    num_rows = len(matrix)
    max_cols = 0
    for row in matrix:
        max_cols = max(max_cols, len(row))

    compressed_form = []
    decompressed_form = [[0] * max_cols for _ in range(num_rows)]

    for i in range(num_rows):
        for j in range(len(matrix[i])):
            value = matrix[i][j]
            if value > 0:
                compressed_form.append([i, j, value])
            decompressed_form[i][j] = value

    result = {
        'compressed_form': compressed_form,
        'decompressed_form': decompressed_form
    }
    return json.dumps(result)