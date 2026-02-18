import json

def compress_sparse_matrix(matrix):
    if not matrix or not matrix[0]:
        return json.dumps({'compressed_form': [], 'decompressed_form': []})

    rows = len(matrix)
    max_cols = 0
    for r in range(rows):
        current_row = matrix[r]
        if current_row and len(current_row) > max_cols:
            max_cols = len(current_row)

    compressed_form = []
    decompressed_form = [[] for _ in range(rows)]
    for r in range(rows):
        new_row = [0] * max_cols
        decompressed_form[r] = new_row

    for r in range(rows):
        current_row = matrix[r]
        current_row_cols = len(current_row)
        for c in range(current_row_cols):
            if current_row[c] != 0:
                compressed_form.append([r, c, current_row[c]])

    for tuple in compressed_form:
        r, c, val = tuple
        decompressed_form[r][c] = val

    result_dict = {}
    result_dict['compressed_form'] = compressed_form
    result_dict['decompressed_form'] = decompressed_form
    return json.dumps(result_dict)